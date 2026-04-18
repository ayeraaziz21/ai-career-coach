"""
ResumeParser — extracts skills and GPA from resume text, PDF, or plain text.
Uses pdfminer.six for PDF parsing and regex word-boundary matching for skills.
No external APIs.
"""

import re
import io

# ── PDF extraction via pdfminer.six ─────────────────────────────────────────
try:
    from pdfminer.high_level import extract_text as pdfminer_extract
    _PDFMINER_AVAILABLE = True
except ImportError:
    _PDFMINER_AVAILABLE = False


# ── Skill dictionary ─────────────────────────────────────────────────────────
# Covers all 207 unique skills found in the training dataset.
# Ordered longest-first within each category so specific patterns beat short ones.

SKILL_CATEGORIES: dict[str, list[str]] = {
    "Programming": [
        "Spring Boot", "Data Structures", "TypeScript", "JavaScript",
        "scikit-learn", "MATLAB", "Python", "Scala", "Swift", "Kotlin",
        "Dart", "Bash", "Java", "PHP", "C++", "OOP", "R",
    ],
    "Web": [
        "React Native", "REST API", "Node.js", "Vue.js", "Bootstrap",
        "WordPress", "Firebase", "React", "HTML", "CSS", "PHP",
    ],
    "Data/ML": [
        "Experimental Design", "Feature Engineering", "Data Visualization",
        "Data Verification", "Database Entry", "Data Management",
        "Data Analysis", "Data Structures", "Machine Learning", "Deep Learning",
        "Computer Vision", "Neural Networks", "Natural Language Processing",
        "A/B Testing", "Marketing Analytics", "Google Analytics",
        "Google Sheets", "Pivot Tables", "TensorFlow", "scikit-learn",
        "Power BI", "Statistics", "PyTorch", "Seaborn", "SciPy",
        "Tableau", "Jupyter", "Pandas", "NumPy", "Keras", "LaTeX",
        "Dashboard", "Reporting", "VLOOKUP", "MS Excel", "Excel", "NLP", "SQL",
        "Data Entry", "Scanning", "Typing",
    ],
    "Cloud/DevOps": [
        "Pipeline automation", "CloudFormation", "Load Balancing",
        "GitLab CI", "Kubernetes", "Prometheus", "Serverless", "Terraform",
        "Ansible", "Jenkins", "CI/CD", "Docker", "Linux", "Azure",
        "Git", "GCP", "AWS", "IAM", "S3",
    ],
    "Cybersecurity": [
        "Penetration Testing", "Network Security", "Ethical Hacking",
        "Kali Linux", "LAN/WAN", "TCP/IP", "Firewalls", "Cryptography",
        "Networking", "SIEM", "CCNP", "CCNA", "Cisco", "BGP", "OSPF",
        "VPN", "CEH",
    ],
    "Design": [
        "Usability Testing", "User Research", "User Interface",
        "After Effects", "Visual Design", "Adobe XD", "CorelDraw",
        "Wireframing", "Prototyping", "Photoshop", "Illustrator",
        "InDesign", "Typography", "InVision", "Branding", "Figma",
        "Zeplin", "Sketch", "Canva", "UI/UX",
    ],
    "Mobile": [
        "React Native", "Flutter", "Android", "Kotlin", "Swift", "Dart",
        "iOS",
    ],
    "Embedded": [
        "Microcontrollers", "Raspberry Pi", "Embedded C", "PCB Design",
        "Arduino", "RTOS", "FPGA", "IoT",
    ],
    "Business": [
        "Stakeholder Management", "Requirement Gathering", "Use Case Diagrams",
        "Milestone Planning", "Budget Management", "Project Management",
        "Project Planning", "Team Management", "Cross-functional",
        "Risk Management", "Critical Thinking", "Problem Solving",
        "Communication Skills", "Time Management", "Business Knowledge",
        "Microsoft Office", "MS Project", "MS Office",
        "Communication", "Leadership", "Negotiation", "Presentation",
        "Teamwork", "Salesforce", "Agile", "Scrum", "Tally", "BPMN",
        "Jira", "CRM", "PMP",
    ],
    "Finance": [
        "Financial Modeling", "Financial Analysis", "Bank Reconciliation",
        "Tax Filing", "Bookkeeping", "QuickBooks", "Accounting", "Economics",
        "Bloomberg", "Valuation", "Forecasting", "Budgeting", "Auditing",
        "Payroll", "IFRS", "Tally", "Excel", "GST",
    ],
    "Content": [
        "Campaign Management", "Email Marketing", "Facebook Ads",
        "Keyword Research", "Digital Marketing", "Content Writing",
        "Marketing Analytics", "Google Analytics", "Social Media",
        "Google Ads", "Copywriting", "WordPress", "Proofreading",
        "Blogging", "Editing", "Creativity", "SEO",
    ],
    "HR": [
        "Talent Acquisition", "Behavioral Assessment", "Target Achievement",
        "Labor Law", "HR Policies", "Recruitment", "Onboarding",
        "B2B Sales", "Cold Calling", "Salesforce", "Payroll", "HRIS",
        "Sales",
    ],
    "Education": [
        "Thesis Supervision", "Curriculum Design", "Academic Writing",
        "Grant Writing", "Experimental Design", "Lab Skills",
        "Publication", "Statistics", "Teaching", "Research",
        "Mentoring", "LaTeX",
    ],
    "Counseling": [
        "Attention to Detail", "Quality Control", "Career Counseling",
        "Child Psychology", "Group Therapy", "Counseling", "Psychology",
        "Empathy",
    ],
}

# Flat ordered list: longest phrase first so "Machine Learning" matches
# before "Marketing" etc., and multi-word phrases beat single words.
_ALL_SKILLS_ORDERED: list[str] = sorted(
    {skill for skills in SKILL_CATEGORIES.values() for skill in skills},
    key=lambda s: (-len(s), s),
)


def _build_pattern(skill: str) -> re.Pattern:
    # Fully escape so +, #, /, . etc. become literal
    escaped = re.escape(skill)

    # Skills that start AND end with a word character
    if re.match(r'^\w', skill) and re.search(r'\w$', skill):
        # "R" special: whole-word, case-insensitive — avoids matching React/Research
        if skill == "R":
            return re.compile(r'\bR\b', re.IGNORECASE)
        return re.compile(r'\b' + escaped + r'\b', re.IGNORECASE)

    # Starts with word char but ends with non-word char (e.g. "C++")
    if re.match(r'^\w', skill):
        return re.compile(r'\b' + escaped, re.IGNORECASE)

    # Starts with non-word char (e.g. ".NET")
    return re.compile(escaped + r'\b', re.IGNORECASE)


# Pre-compile all patterns once at module load
_PATTERNS: list[tuple[str, re.Pattern]] = [
    (skill, _build_pattern(skill)) for skill in _ALL_SKILLS_ORDERED
]

# Reverse lookup: lowercase skill → canonical casing
_SKILL_CANONICAL: dict[str, str] = {s.lower(): s for s in _ALL_SKILLS_ORDERED}


class ResumeParser:

    def __init__(self):
        self._patterns = _PATTERNS
        self._categories = SKILL_CATEGORIES

    # ── Text extraction ───────────────────────────────────────────────────────

    def parse_pdf(self, file_bytes: bytes) -> str:
        """Extract text from PDF bytes using pdfminer.six."""
        if not _PDFMINER_AVAILABLE:
            return ""
        try:
            return pdfminer_extract(io.BytesIO(file_bytes)) or ""
        except Exception:
            return ""

    def parse_txt(self, file_bytes: bytes) -> str:
        """Decode raw text bytes, trying UTF-8 then latin-1."""
        for enc in ("utf-8", "latin-1", "cp1252"):
            try:
                return file_bytes.decode(enc)
            except (UnicodeDecodeError, AttributeError):
                continue
        return ""

    # ── Skill extraction ──────────────────────────────────────────────────────

    def extract_skills(self, text: str) -> list[str]:
        """
        Match skill keywords against text using pre-compiled word-boundary
        patterns (longest-first order prevents short skills swallowing long ones).
        Returns a deduplicated list preserving canonical casing.
        """
        found: dict[str, bool] = {}          # canonical skill → seen
        for skill, pattern in self._patterns:
            if skill in found:
                continue
            if pattern.search(text):
                found[skill] = True
        return list(found.keys())

    # ── GPA / CGPA extraction ─────────────────────────────────────────────────

    def extract_gpa(self, text: str) -> float | None:
        """
        Detects patterns: GPA: 3.5 | CGPA: 3.8 | 3.5/4.0 | Percentage: 82
        Returns the numeric value (percentage if >4, raw if ≤4), or None.
        """
        patterns = [
            # "GPA: 3.5" or "CGPA 3.8/4.0"
            r'(?:CGPA|GPA)\s*[:/]?\s*(\d+(?:\.\d+)?)\s*(?:/\s*\d+(?:\.\d+)?)?',
            # "3.5/4.0" or "3.8/5.0"
            r'(\d+(?:\.\d+)?)\s*/\s*(?:4|5)(?:\.0)?',
            # "Percentage: 85" or "Marks: 78%"
            r'(?:Percentage|Marks|Score)\s*[:/]?\s*(\d+(?:\.\d+)?)\s*%?',
        ]
        for pat in patterns:
            m = re.search(pat, text, re.IGNORECASE)
            if m:
                val = float(m.group(1))
                return val   # caller decides GPA vs percentage
        return None

    # ── Education level extraction ────────────────────────────────────────────

    def extract_education_level(self, text: str) -> str:
        t = text.lower()

        if any(k in t for k in [
            'ph.d', 'phd', 'doctorate', 'doctoral',
            'd.phil', 'doctor of philosophy',
        ]):
            return "PhD"

        if any(k in t for k in [
            'master of', 'masters', 'msc', 'm.sc',
            'mba', 'm.b.a', 'meng', 'm.eng',
            'm.tech', 'mtech', 'm.s.', ' ms ',
            'postgraduate', 'post graduate', 'pg ',
        ]):
            return "Master's"

        if any(k in t for k in [
            'bachelor', 'b.sc', 'bsc', 'b.tech',
            'btech', 'b.e.', ' be ', 'beng',
            'b.a.', ' ba ', 'bba', 'bca', 'bcom',
            'b.com', 'b.f.a', 'bfa', 'undergraduate',
            'university', 'college degree',
        ]):
            return "Bachelor's"

        if any(k in t for k in [
            'intermediate', 'a-level', 'a level',
            'hsc', 'higher secondary', '12th grade',
            'grade 12', 'year 12', 'sixth form',
        ]):
            return "Intermediate"

        if any(k in t for k in [
            'matric', 'o-level', 'o level',
            'ssc', 'secondary school', '10th grade',
            'grade 10', 'gcse',
        ]):
            return "Matric"

        return "Bachelor's"

    # ── Specialization extraction ─────────────────────────────────────────────

    def extract_specialization(self, text: str) -> str:
        t = text.lower()

        # Arts & Design — check first, very specific phrases
        if any(k in t for k in [
            'graphic designer', 'graphic design intern',
            'junior graphic designer', 'adobe photoshop',
            'adobe illustrator', 'adobe indesign',
            'adobe after effects', 'motion graphic',
            'brand design', 'logo design', 'typography',
            'fine art', 'visual art', 'graphic design',
            'illustration', 'animation', 'b.f.a', 'bfa',
            'bachelor of fine', 'bachelor of arts',
            'b.a.', ' ba ', 'design school', 'art school',
            'fashion design', 'interior design',
            'industrial design', 'visual communication',
            'digital media', 'creative art', 'applied art',
            'media art',
        ]):
            return "Arts"

        # Computer Science & IT
        if any(k in t for k in [
            'computer science', 'software engineering',
            'software development', 'information technology',
            'computer engineering', 'it ', 'b.tech cs',
            'bsc cs', 'bsc it', 'msc cs', 'msc it',
            'artificial intelligence', 'data science',
            'cybersecurity', 'web development',
            'mobile development', 'machine learning',
            'computer application', 'bca', 'mca',
        ]):
            return "Computer Science"

        # Engineering (non-CS)
        if any(k in t for k in [
            'mechanical engineering', 'civil engineering',
            'electrical engineering', 'chemical engineering',
            'aerospace engineering', 'biomedical engineering',
            'environmental engineering', 'industrial engineering',
            'structural engineering', 'petroleum engineering',
            'b.tech', 'be ', 'b.e.', 'beng',
            'engineering degree', 'tech degree',
        ]):
            return "Engineering"

        # Finance & Accounting
        if any(k in t for k in [
            'finance', 'accounting', 'economics',
            'commerce', 'b.com', 'bcom', 'm.com',
            'financial', 'banking', 'investment',
            'chartered accountant', 'ca ', 'cfa',
            'actuarial', 'taxation', 'audit',
        ]):
            return "Finance"

        # Business & Management
        if any(k in t for k in [
            'business administration', 'mba',
            'business management', 'management studies',
            'bba', 'business school', 'marketing',
            'human resources', 'operations management',
            'supply chain', 'entrepreneurship',
            'project management degree',
        ]):
            return "Business"

        # Psychology & Social Sciences
        if any(k in t for k in [
            'psychology', 'counseling', 'counselling',
            'social work', 'sociology', 'anthropology',
            'behavioral science', 'cognitive science',
            'mental health', 'therapy', 'psychiatry',
        ]):
            return "Psychology"

        # Mathematics & Statistics
        if any(k in t for k in [
            'mathematics', 'statistics', 'maths',
            'applied math', 'pure math', 'actuarial',
            'quantitative', 'operations research',
        ]):
            return "Mathematics"

        # Medicine & Health
        if any(k in t for k in [
            'medicine', 'medical', 'pharmacy',
            'nursing', 'dentistry', 'mbbs', 'md ',
            'public health', 'health science',
            'biomedical', 'clinical', 'healthcare',
            'physiotherapy', 'nutrition',
        ]):
            return "Medicine"

        # General Science
        if any(k in t for k in [
            'physics', 'chemistry', 'biology',
            'biochemistry', 'biotechnology', 'microbiology',
            'environmental science', 'earth science',
            'neuroscience', 'genetics', 'molecular',
            'b.sc', 'bsc', 'master of science', 'msc',
        ]):
            return "Science"

        # Law
        if any(k in t for k in [
            'law', 'legal', 'llb', 'llm', 'juris',
            'attorney', 'advocate', 'barrister',
            'criminal justice', 'paralegal',
        ]):
            return "Law"

        # Education
        if any(k in t for k in [
            'education', 'teaching', 'pedagogy',
            'curriculum', 'b.ed', 'bed', 'm.ed',
            'early childhood', 'special education',
        ]):
            return "Education"

        return "Computer Science"

    # ── Compound extractor ────────────────────────────────────────────────────

    def extract_all_info(self, text: str) -> dict:
        skills  = self.extract_skills(text)
        gpa     = self.extract_gpa(text)
        edu     = self.extract_education_level(text)
        spec    = self.extract_specialization(text)

        skill_set = {s.lower() for s in skills}
        by_cat: dict[str, list[str]] = {}
        for cat, cat_skills in self._categories.items():
            matched = [s for s in cat_skills if s.lower() in skill_set]
            by_cat[cat] = matched

        return {
            "skills":              skills,
            "gpa":                 gpa,
            "skill_count":         len(skills),
            "skills_by_category":  by_cat,
            "education_level":     edu,
            "specialization":      spec,
        }
