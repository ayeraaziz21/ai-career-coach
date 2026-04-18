"""
Synthetic career dataset — designed to target 85-93% model accuracy.

Strategy for realistic difficulty:
- Each career has SIGNATURE skills (strong signal) but 35% of rows skip them
  entirely, producing cluster-only rows that genuinely confuse similar careers.
- Adjacent careers (DevOps/Cloud, DataSci/ML, etc.) share a large CLUSTER pool
  so those rows look identical and the model must guess within the cluster.
- 40% of rows get 1-2 global noise skills (Python, SQL, Excel, etc.)
- 20% of rows get 1 skill from an explicitly "confusable" sibling career.
- CGPA is kept as integer to avoid spurious precision.

Run: python data/generate_dataset.py
"""

import os, random
import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

OUT_PATH = os.path.join(os.path.dirname(__file__), "career_dataset.xlsx")
N_ROWS   = 8000

# ── Global noise (appears across many careers) ───────────────────────────────
GLOBAL_NOISE = [
    "Python", "SQL", "Excel", "Git", "Linux", "MS Office",
    "Data Analysis", "Agile", "Statistics", "Research",
    "Communication", "Leadership", "Teamwork", "Problem Solving",
    "Presentation", "Time Management", "Critical Thinking",
]

# ── Cluster pools — shared equally within a cluster ──────────────────────────
# These are the "hard to distinguish" skills used in confused rows.
CLUSTER = {
    "software":   ["Python", "Git", "SQL", "Linux", "Agile", "OOP", "REST API"],
    "data":       ["Python", "SQL", "Statistics", "Data Analysis", "Excel",
                   "Machine Learning", "R", "Pandas", "Data Visualization"],
    "infra":      ["Linux", "Docker", "AWS", "Kubernetes",
                   "Networking", "Firewalls", "Terraform", "Cloud"],
    "design":     ["Figma", "Canva", "Prototyping", "Creativity",
                   "Adobe XD", "User Interface", "Visual Design"],
    "marketing":  ["SEO", "Social Media", "Content Writing",
                   "Digital Marketing", "Communication", "Branding"],
    "management": ["Communication", "Leadership", "Agile", "Excel",
                   "MS Office", "Project Planning", "Stakeholder Management"],
    "finance":    ["Excel", "Accounting", "Financial Analysis",
                   "SQL", "MS Office", "Reporting", "Budgeting"],
    "academic":   ["Research", "Statistics", "Python", "R",
                   "Communication", "Data Analysis", "Academic Writing"],
}

# ── Career profiles ──────────────────────────────────────────────────────────
# signature    – skills unique to this career (used in CLEAR rows only)
# cluster      – pool used in confused rows (shared with siblings)
# sibling      – career to cross-contaminate with 20% of the time
# n_sig        – (min, max) signature skills sampled per clear row
# edu / spec / cgpa / certs — same as before

PROFILES = {
    "Software Engineer": {
        "signature": ["Java", "Algorithms", "Data Structures", "OOP", "C++", "Spring Boot"],
        "cluster":   "software",
        "sibling":   "ML Engineer",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.50, "Master's": 0.35, "Intermediate": 0.10, "PhD": 0.05},
        "spec": {"Computer Science": 0.65, "Engineering": 0.25, "Information Technology": 0.10},
        "cgpa": (76, 9),
        "certs": ["Oracle Java Certified", "AWS Certified Developer",
                  "No Certification", "No Certification", "No Certification", "Google Associate Cloud Engineer"],
    },
    "ML Engineer": {
        "signature": ["Deep Learning", "TensorFlow", "PyTorch", "NLP", "Computer Vision", "Keras"],
        "cluster":   "data",
        "sibling":   "Data Scientist",
        "n_sig": (2, 3),
        "edu":  {"Master's": 0.55, "Bachelor's": 0.30, "PhD": 0.15},
        "spec": {"Computer Science": 0.60, "Engineering": 0.25, "Mathematics": 0.15},
        "cgpa": (82, 7),
        "certs": ["TensorFlow Developer Certificate", "Deep Learning Specialization",
                  "No Certification", "AWS ML Specialty", "No Certification", "No Certification"],
    },
    "Data Scientist": {
        "signature": ["Tableau", "Jupyter", "NumPy", "Seaborn", "Feature Engineering", "A/B Testing"],
        "cluster":   "data",
        "sibling":   "ML Engineer",
        "n_sig": (2, 3),
        "edu":  {"Master's": 0.50, "Bachelor's": 0.35, "PhD": 0.15},
        "spec": {"Computer Science": 0.45, "Mathematics": 0.30, "Engineering": 0.15, "Science": 0.10},
        "cgpa": (80, 8),
        "certs": ["Google Data Analytics", "IBM Data Science",
                  "No Certification", "Cloudera Data Scientist", "No Certification", "No Certification"],
    },
    "Data Analyst": {
        "signature": ["Power BI", "Reporting", "Dashboard", "VLOOKUP", "Pivot Tables", "Google Analytics"],
        "cluster":   "data",
        "sibling":   "Business Analyst",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.30, "Intermediate": 0.10, "Diploma": 0.05},
        "spec": {"Commerce": 0.35, "Computer Science": 0.30, "Business": 0.20, "Finance": 0.15},
        "cgpa": (72, 8),
        "certs": ["Google Data Analytics", "Microsoft Power BI",
                  "No Certification", "Tableau Desktop Specialist", "No Certification", "No Certification"],
    },
    "Web Developer": {
        "signature": ["HTML", "CSS", "JavaScript", "React", "Bootstrap", "PHP", "Node.js", "Vue.js"],
        "cluster":   "software",
        "sibling":   "Mobile App Developer",
        "n_sig": (3, 4),
        "edu":  {"Bachelor's": 0.55, "Intermediate": 0.20, "Master's": 0.15, "Diploma": 0.10},
        "spec": {"Computer Science": 0.65, "Information Technology": 0.25, "Engineering": 0.10},
        "cgpa": (71, 9),
        "certs": ["Meta Front-End Developer", "freeCodeCamp",
                  "No Certification", "No Certification", "No Certification", "AWS Certified Developer"],
    },
    "Mobile App Developer": {
        "signature": ["Flutter", "Android", "iOS", "Kotlin", "Swift", "Dart", "React Native", "Firebase"],
        "cluster":   "software",
        "sibling":   "Web Developer",
        "n_sig": (3, 4),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.30, "Intermediate": 0.10, "Diploma": 0.05},
        "spec": {"Computer Science": 0.70, "Engineering": 0.20, "Information Technology": 0.10},
        "cgpa": (73, 8),
        "certs": ["Google Associate Android Developer", "Apple Developer Certification",
                  "No Certification", "No Certification", "No Certification"],
    },
    "DevOps Engineer": {
        "signature": ["CI/CD", "Jenkins", "Ansible", "GitLab CI", "Pipeline Automation", "Prometheus"],
        "cluster":   "infra",
        "sibling":   "Cloud Engineer",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.30, "Intermediate": 0.10, "Diploma": 0.05},
        "spec": {"Computer Science": 0.55, "Engineering": 0.30, "Information Technology": 0.15},
        "cgpa": (73, 8),
        "certs": ["AWS DevOps Professional", "CKA Kubernetes",
                  "No Certification", "HashiCorp Terraform Associate", "No Certification", "No Certification"],
    },
    "Cybersecurity Analyst": {
        "signature": ["Ethical Hacking", "CEH", "Cryptography", "Penetration Testing", "Kali Linux", "SIEM"],
        "cluster":   "infra",
        "sibling":   "Network Engineer",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.30, "Intermediate": 0.10, "PhD": 0.05},
        "spec": {"Computer Science": 0.60, "Engineering": 0.25, "Information Technology": 0.15},
        "cgpa": (75, 8),
        "certs": ["CEH", "CompTIA Security+", "CISSP", "No Certification", "OSCP", "No Certification", "No Certification"],
    },
    "Cloud Engineer": {
        "signature": ["Azure", "GCP", "Serverless", "CloudFormation", "IAM", "S3", "Load Balancing"],
        "cluster":   "infra",
        "sibling":   "DevOps Engineer",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.30, "Intermediate": 0.08, "PhD": 0.07},
        "spec": {"Computer Science": 0.60, "Engineering": 0.30, "Information Technology": 0.10},
        "cgpa": (75, 8),
        "certs": ["AWS Solutions Architect", "Azure Administrator",
                  "Google Cloud Professional", "No Certification", "No Certification", "No Certification"],
    },
    "UI/UX Designer": {
        "signature": ["Wireframing", "User Research", "Usability Testing", "InVision", "Zeplin", "Sketch"],
        "cluster":   "design",
        "sibling":   "Graphic Designer",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.20, "Intermediate": 0.15, "Diploma": 0.10},
        "spec": {"Arts": 0.45, "Computer Science": 0.35, "Management": 0.20},
        "cgpa": (69, 9),
        "certs": ["Google UX Design Certificate", "Interaction Design Foundation",
                  "Adobe Certified Professional", "No Certification", "No Certification", "No Certification"],
    },
    "Graphic Designer": {
        "signature": ["Photoshop", "Illustrator", "CorelDraw", "InDesign", "Typography", "After Effects"],
        "cluster":   "design",
        "sibling":   "UI/UX Designer",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.50, "Intermediate": 0.25, "Master's": 0.15, "Diploma": 0.10},
        "spec": {"Arts": 0.70, "Computer Science": 0.15, "Management": 0.15},
        "cgpa": (65, 9),
        "certs": ["Adobe Certified Expert", "Canva Design School", "No Certification", "No Certification", "No Certification"],
    },
    "Business Analyst": {
        "signature": ["Requirement Gathering", "Business Knowledge", "JIRA", "BPMN", "Use Case Diagrams"],
        "cluster":   "management",
        "sibling":   "Data Analyst",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.50, "Master's": 0.40, "Intermediate": 0.05, "PhD": 0.05},
        "spec": {"Business": 0.50, "Commerce": 0.25, "Computer Science": 0.15, "Management": 0.10},
        "cgpa": (75, 8),
        "certs": ["CBAP", "PMI-PBA", "No Certification", "Agile BA Certificate", "No Certification", "No Certification"],
    },
    "Financial Analyst": {
        "signature": ["Bloomberg", "Economics", "Financial Modeling", "Valuation", "Forecasting", "IFRS"],
        "cluster":   "finance",
        "sibling":   "Junior Accountant",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.45, "Master's": 0.45, "Intermediate": 0.05, "PhD": 0.05},
        "spec": {"Finance": 0.60, "Commerce": 0.25, "Business": 0.10, "Economics": 0.05},
        "cgpa": (78, 8),
        "certs": ["CFA", "CPA", "FRM", "Bloomberg Market Concepts", "No Certification", "No Certification", "No Certification"],
    },
    "Marketing Executive": {
        "signature": ["Google Ads", "Email Marketing", "Facebook Ads", "Campaign Management", "Marketing Analytics"],
        "cluster":   "marketing",
        "sibling":   "Content Writer",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.25, "Intermediate": 0.15, "Diploma": 0.05},
        "spec": {"Business": 0.50, "Management": 0.25, "Arts": 0.15, "Commerce": 0.10},
        "cgpa": (68, 9),
        "certs": ["Google Digital Marketing", "HubSpot Marketing",
                  "Facebook Blueprint", "No Certification", "No Certification", "No Certification"],
    },
    "HR Manager": {
        "signature": ["Recruitment", "HRIS", "Payroll", "Talent Acquisition", "Labor Law", "Onboarding", "HR Policies"],
        "cluster":   "management",
        "sibling":   "Project Manager",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.45, "Master's": 0.45, "Intermediate": 0.05, "PhD": 0.05},
        "spec": {"Psychology": 0.40, "Business": 0.35, "Management": 0.20, "Commerce": 0.05},
        "cgpa": (72, 8),
        "certs": ["SHRM-CP", "PHR", "CHRP", "No Certification", "No Certification", "No Certification"],
    },
    "Project Manager": {
        "signature": ["Scrum", "MS Project", "Risk Management", "Budget Management", "Milestone Planning", "PMP"],
        "cluster":   "management",
        "sibling":   "Business Analyst",
        "n_sig": (2, 3),
        "edu":  {"Master's": 0.55, "Bachelor's": 0.35, "PhD": 0.05, "Intermediate": 0.05},
        "spec": {"Business": 0.40, "Engineering": 0.30, "Management": 0.20, "Computer Science": 0.10},
        "cgpa": (77, 8),
        "certs": ["PMP", "Prince2", "CSM", "PMI-ACP", "No Certification", "No Certification", "No Certification"],
    },
    "Research Scientist": {
        "signature": ["MATLAB", "Lab Skills", "Grant Writing", "LaTeX", "SciPy", "Experimental Design"],
        "cluster":   "academic",
        "sibling":   "Professor",
        "n_sig": (2, 3),
        "edu":  {"PhD": 0.50, "Master's": 0.40, "Bachelor's": 0.10},
        "spec": {"Science": 0.40, "Engineering": 0.25, "Mathematics": 0.20, "Computer Science": 0.15},
        "cgpa": (85, 6),
        "certs": ["IEEE Membership", "Research Fellowship", "No Certification", "No Certification", "No Certification"],
    },
    "Professor": {
        "signature": ["Teaching", "Curriculum Design", "Thesis Supervision", "Academic Writing", "Mentoring", "Publication"],
        "cluster":   "academic",
        "sibling":   "Research Scientist",
        "n_sig": (2, 3),
        "edu":  {"PhD": 0.65, "Master's": 0.30, "Bachelor's": 0.05},
        "spec": {"Science": 0.30, "Engineering": 0.25, "Computer Science": 0.20,
                 "Mathematics": 0.15, "Arts": 0.10},
        "cgpa": (87, 6),
        "certs": ["HEC Approved", "Postdoctoral Fellowship", "No Certification", "No Certification", "No Certification"],
    },
    "School Counselor": {
        "signature": ["Counseling", "Psychology", "Empathy", "Child Psychology",
                      "Behavioral Assessment", "Career Counseling", "Group Therapy"],
        "cluster":   "management",
        "sibling":   "HR Manager",
        "n_sig": (3, 4),
        "edu":  {"Bachelor's": 0.40, "Master's": 0.50, "PhD": 0.10},
        "spec": {"Psychology": 0.70, "Education": 0.20, "Management": 0.10},
        "cgpa": (72, 8),
        "certs": ["Licensed Counselor", "Child Psychology Certificate", "No Certification", "No Certification", "No Certification"],
    },
    "Junior Accountant": {
        "signature": ["Tally", "GST", "Bookkeeping", "Tax Filing", "Bank Reconciliation", "Auditing", "QuickBooks"],
        "cluster":   "finance",
        "sibling":   "Financial Analyst",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.60, "Intermediate": 0.25, "Master's": 0.10, "Diploma": 0.05},
        "spec": {"Commerce": 0.55, "Finance": 0.30, "Business": 0.15},
        "cgpa": (64, 8),
        "certs": ["ACCA Part Qualified", "Tally Certified", "No Certification", "No Certification", "No Certification"],
    },
    "Sales Manager": {
        "signature": ["Sales", "Negotiation", "CRM", "Target Achievement", "Cold Calling", "B2B Sales", "Salesforce"],
        "cluster":   "management",
        "sibling":   "Marketing Executive",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.50, "Intermediate": 0.25, "Master's": 0.20, "Matric": 0.05},
        "spec": {"Business": 0.50, "Management": 0.25, "Commerce": 0.15, "Arts": 0.10},
        "cgpa": (63, 9),
        "certs": ["Salesforce Certified", "HubSpot Sales", "No Certification", "No Certification", "No Certification"],
    },
    "Content Writer": {
        "signature": ["Blogging", "Copywriting", "Editing", "Proofreading", "WordPress", "Keyword Research"],
        "cluster":   "marketing",
        "sibling":   "Marketing Executive",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Intermediate": 0.20, "Master's": 0.20, "Diploma": 0.05},
        "spec": {"Arts": 0.55, "Management": 0.20, "Business": 0.15, "Science": 0.10},
        "cgpa": (67, 9),
        "certs": ["HubSpot Content Marketing", "Google Digital Marketing", "No Certification", "No Certification", "No Certification"],
    },
    "Embedded Systems Engineer": {
        "signature": ["Arduino", "RTOS", "IoT", "Microcontrollers", "PCB Design", "FPGA", "Raspberry Pi"],
        "cluster":   "software",
        "sibling":   "Software Engineer",
        "n_sig": (3, 4),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.35, "Intermediate": 0.05, "PhD": 0.05},
        "spec": {"Engineering": 0.65, "Electronics": 0.25, "Computer Science": 0.10},
        "cgpa": (75, 8),
        "certs": ["ARM Accredited Engineer", "IoT Certified", "No Certification", "No Certification", "No Certification"],
    },
    "Data Entry Operator": {
        "signature": ["Typing", "Attention to Detail", "Data Verification",
                      "Data Management", "Google Sheets", "Database Entry", "Scanning"],
        "cluster":   "finance",
        "sibling":   "Junior Accountant",
        "n_sig": (2, 4),
        "edu":  {"Matric": 0.30, "Intermediate": 0.45, "Bachelor's": 0.20, "Diploma": 0.05},
        "spec": {"Commerce": 0.35, "Business": 0.25, "Arts": 0.20, "Science": 0.20},
        "cgpa": (56, 8),
        "certs": ["MS Office Specialist", "No Certification", "No Certification", "No Certification", "No Certification"],
    },
    "Network Engineer": {
        "signature": ["CCNA", "TCP/IP", "Cisco", "VPN", "LAN/WAN", "BGP", "OSPF", "CCNP"],
        "cluster":   "infra",
        "sibling":   "Cybersecurity Analyst",
        "n_sig": (2, 3),
        "edu":  {"Bachelor's": 0.55, "Master's": 0.25, "Intermediate": 0.15, "Diploma": 0.05},
        "spec": {"Computer Science": 0.50, "Engineering": 0.30, "Information Technology": 0.20},
        "cgpa": (71, 8),
        "certs": ["CCNA", "CCNP", "CompTIA Network+", "No Certification", "No Certification", "No Certification"],
    },
}

CAREERS_LIST    = list(PROFILES.keys())
ROWS_PER_CAREER = N_ROWS // len(CAREERS_LIST)
EXTRA           = N_ROWS - ROWS_PER_CAREER * len(CAREERS_LIST)


def weighted_choice(d: dict) -> str:
    keys  = list(d.keys())
    probs = list(d.values())
    s     = sum(probs)
    return np.random.choice(keys, p=[p / s for p in probs])


def gen_skills(career: str) -> str:
    p           = PROFILES[career]
    sig_pool    = p["signature"]
    clust_pool  = CLUSTER[p["cluster"]]
    sibling     = p.get("sibling")
    n_sig_lo, n_sig_hi = p["n_sig"]

    roll = random.random()

    if roll < 0.35:
        # ── CONFUSED ROW: only cluster skills + noise ──────────────────
        # Model genuinely cannot distinguish this from the sibling career
        pool    = [s for s in clust_pool]
        n       = random.randint(3, min(5, len(pool)))
        chosen  = random.sample(pool, n)

    elif roll < 0.55 and sibling:
        # ── SIBLING-CONTAMINATED ROW ────────────────────────────────────
        # Mix this career's signature with the sibling's signature
        sib_sig = PROFILES[sibling]["signature"]
        n_own   = random.randint(1, 2)
        n_sib   = random.randint(1, 2)
        chosen  = (random.sample(sig_pool, min(n_own, len(sig_pool))) +
                   random.sample(sib_sig,  min(n_sib, len(sib_sig))))
        # Add 1-2 cluster skills
        extra_pool = [s for s in clust_pool if s not in chosen]
        if extra_pool:
            chosen += random.sample(extra_pool, min(2, len(extra_pool)))

    else:
        # ── CLEAR ROW: signature + cluster ──────────────────────────────
        n_sig  = random.randint(n_sig_lo, min(n_sig_hi, len(sig_pool)))
        chosen = random.sample(sig_pool, n_sig)
        extra  = [s for s in clust_pool if s not in chosen]
        n_dom  = random.randint(1, min(3, len(extra)))
        chosen += random.sample(extra, n_dom)

    # 40% chance: add 1-2 global noise skills
    if random.random() < 0.40:
        noise_candidates = [s for s in GLOBAL_NOISE if s not in chosen]
        if noise_candidates:
            n_noise = random.randint(1, 2)
            chosen += random.sample(noise_candidates, min(n_noise, len(noise_candidates)))

    random.shuffle(chosen)
    return ", ".join(chosen)


def gen_cgpa(profile: dict) -> int:
    mean, std = profile["cgpa"]
    return max(40, min(100, int(np.random.normal(mean, std))))


rows = []
for i, career in enumerate(CAREERS_LIST):
    n = ROWS_PER_CAREER + (1 if i < EXTRA else 0)
    p = PROFILES[career]
    for _ in range(n):
        rows.append({
            "Education Level":    weighted_choice(p["edu"]),
            "Specialization":     weighted_choice(p["spec"]),
            "Skills":             gen_skills(career),
            "Certifications":     random.choice(p["certs"]),
            "CGPA/Percentage":    gen_cgpa(p),
            "Recommended Career": career,
        })

df = pd.DataFrame(rows)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

pre = len(df)
df.drop_duplicates(inplace=True)
df.reset_index(drop=True, inplace=True)
post = len(df)

print(f"Pre-dedup:  {pre:,} rows")
print(f"Post-dedup: {post:,} rows  ({post/pre*100:.1f}% retained)")
df.to_excel(OUT_PATH, index=False)
print(f"\nDataset saved: {OUT_PATH}")
print(f"Shape: {df.shape}")
print(f"\nCareer distribution:\n{df['Recommended Career'].value_counts().sort_index().to_string()}")
