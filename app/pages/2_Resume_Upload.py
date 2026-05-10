import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import streamlit as st
import plotly.graph_objects as go

from ml.roadmap_generator import generate_roadmap

st.set_page_config(
    page_title="Career Predictor — Resume Upload",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Dark theme CSS ────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Base */
.stApp { background-color: #1E1E2E !important; }
#MainMenu, footer, header { visibility: hidden; }

[data-testid="stSidebar"] {
    background-color: #1E1E2E !important;
    border-right: 1px solid #3A3A5C;
}
[data-testid="stSidebar"] * { color: #E0E0E0 !important; }

/* Text */
p, span, div { color: #E0E0E0; }
h1, h2, h3, h4 { color: #FFFFFF !important; }
.stMarkdown { color: #E0E0E0 !important; }
.stCaption p { color: #A89EFF !important; }

/* Widget labels */
.stFileUploader label { color: #A89EFF !important; font-weight: 600 !important; }

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #6C63FF, #5A52D5) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.65rem 1.8rem;
    font-weight: 600; font-size: 1rem;
    width: 100%;
    box-shadow: 0 4px 15px rgba(108,99,255,0.4);
    transition: all 0.25s ease;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #5A52D5, #4840C0) !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(108,99,255,0.55);
}

/* File uploader box */
[data-testid="stFileUploader"] {
    background-color: #2A2A3E !important;
    border: 2px dashed #3A3A5C !important;
    border-radius: 12px !important;
}

/* Dataframe */
[data-testid="stDataFrame"] { background-color: #2A2A3E !important; }
.stDataFrame th { background-color: #3A3A5C !important; color: #A89EFF !important; }
.stDataFrame td { color: #E0E0E0 !important; }

/* Expander */
[data-testid="stExpander"] {
    background-color: #2A2A3E !important;
    border: 1px solid #3A3A5C !important;
    border-radius: 10px;
}
[data-testid="stExpander"] summary { color: #A89EFF !important; font-weight: 600; }

/* Divider */
hr { border-color: #3A3A5C !important; }

/* Page header */
.page-header {
    background: linear-gradient(135deg, #2A2A3E 0%, #3A3A5C 100%);
    border-radius: 14px; padding: 2rem 2.5rem;
    margin-bottom: 1.8rem;
    border: 1px solid #3A3A5C;
    box-shadow: 0 6px 24px rgba(0,0,0,0.4);
}
.page-title    { font-size: 2.2rem; font-weight: 800; color: #FFFFFF; margin: 0 0 0.3rem; }
.page-subtitle { font-size: 1rem; color: #A89EFF; margin: 0; }

/* Info card */
.info-card {
    background: #2A2A3E;
    border-radius: 12px; padding: 1.4rem 1.8rem;
    border: 1px solid #3A3A5C;
    margin-bottom: 1.5rem;
}
.info-card ul { color: #E0E0E0; font-size: 0.93rem; line-height: 1.8; margin: 0; padding-left: 1.2rem; }
.info-card-title {
    font-size: 0.78rem; font-weight: 700;
    color: #A89EFF; text-transform: uppercase;
    letter-spacing: 0.09em; margin-bottom: 0.6rem;
}

/* Skills panel */
.skills-panel {
    background: #2A2A3E; border-radius: 12px;
    padding: 1.2rem 1.5rem; margin: 1rem 0;
    border: 1px solid #3A3A5C;
}
.skills-panel-title {
    font-size: 0.78rem; font-weight: 700;
    color: #A89EFF; margin-bottom: 0.6rem;
    text-transform: uppercase; letter-spacing: 0.06em;
}
.skill-chip {
    display: inline-block; background: #6C63FF; color: #fff;
    border-radius: 20px; padding: 0.2rem 0.75rem; margin: 3px;
    font-size: 0.82rem; font-weight: 600;
}
.skill-chip-cat {
    display: inline-block; background: rgba(108,99,255,0.2); color: #A89EFF;
    border-radius: 6px; padding: 0.15rem 0.5rem; margin: 2px 2px 6px;
    font-size: 0.75rem; font-weight: 600;
}

/* GPA box */
.gpa-box {
    background: rgba(0,212,170,0.1); border: 1px solid #00D4AA;
    border-radius: 10px; padding: 0.8rem 1.2rem;
    display: inline-block; margin: 0.5rem 0;
}
.gpa-box-label { font-size: 0.75rem; color: #00D4AA; font-weight: 700; }
.gpa-box-value { font-size: 1.4rem; font-weight: 800; color: #00D4AA; }

/* Result header */
.result-header {
    background: linear-gradient(135deg, #2A2A3E, #3A3A5C);
    border-radius: 14px; padding: 1.2rem 2rem;
    margin: 1.5rem 0 1.2rem;
    border: 1px solid #6C63FF;
    box-shadow: 0 4px 16px rgba(108,99,255,0.2);
}
.result-header-text { font-size: 1.6rem; font-weight: 800; color: #FFFFFF; margin: 0; }

/* Career cards */
.career-card {
    background: #2A2A3E;
    border-radius: 14px; padding: 1.5rem 1.3rem; text-align: center;
    border: 1px solid #3A3A5C;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    height: 100%;
}
.career-rank  { font-size: 0.9rem; font-weight: 700; color: #A89EFF; margin-bottom: 0.5rem; }
.career-name  { font-size: 1.15rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0.8rem; }
.career-score { font-size: 1.8rem; font-weight: 800; margin-bottom: 0.5rem; }
.career-label { font-size: 0.75rem; color: #A89EFF; margin-top: 4px; }

/* Footer */
.footer-note { text-align:center; color:#5A5A72; font-size:0.82rem; margin-top:1.5rem; }
</style>
""", unsafe_allow_html=True)

# ── Course suggestions ────────────────────────────────────────────────────────
COURSES: dict[str, str] = {
    "Python":              "Python for Everybody — Coursera (Free audit)",
    "SQL":                 "SQL Tutorial — W3Schools (Free)",
    "Machine Learning":    "ML Crash Course — Google (Free)",
    "Deep Learning":       "Deep Learning Specialization — Coursera",
    "TensorFlow":          "TensorFlow Developer Certificate — Coursera",
    "PyTorch":             "PyTorch Tutorials — pytorch.org (Free)",
    "Data Analysis":       "Data Analysis with Python — freeCodeCamp",
    "Statistics":          "Statistics with Python — Coursera",
    "Pandas":              "Pandas Tutorial — Kaggle (Free)",
    "NumPy":               "NumPy Tutorial — W3Schools (Free)",
    "Tableau":             "Tableau Training — Tableau Public (Free)",
    "Power BI":            "Power BI Tutorial — Microsoft Learn (Free)",
    "Excel":               "Excel for Beginners — GCFGlobal (Free)",
    "Docker":              "Docker for Beginners — TechWorld YouTube (Free)",
    "Kubernetes":          "Kubernetes Tutorial — freeCodeCamp (Free)",
    "AWS":                 "AWS Cloud Practitioner — AWS Training (Free)",
    "Azure":               "Azure Fundamentals — Microsoft Learn (Free)",
    "GCP":                 "Google Cloud Skills Boost — Google (Free)",
    "Git":                 "Git & GitHub — The Odin Project (Free)",
    "Linux":               "Linux Command Line — edX (Free)",
    "React":               "React Tutorial — react.dev (Free)",
    "JavaScript":          "JavaScript — The Odin Project (Free)",
    "HTML":                "HTML & CSS — freeCodeCamp (Free)",
    "Node.js":             "Node.js Tutorial — nodejs.dev (Free)",
    "Django":              "Django for Beginners — djangoproject.com",
    "Flutter":             "Flutter Dev — flutter.dev (Free)",
    "Android":             "Android Development — Google Codelabs (Free)",
    "iOS":                 "Swift Tutorials — Apple Developer (Free)",
    "Figma":               "Figma Tutorial — Figma YouTube (Free)",
    "Adobe XD":            "Adobe XD Tutorial — Adobe YouTube (Free)",
    "Photoshop":           "Photoshop for Beginners — YouTube",
    "UI/UX":               "Google UX Design Certificate — Coursera",
    "Canva":               "Canva Design School — Canva (Free)",
    "Network Security":    "Network Security — Cybrary (Free)",
    "Ethical Hacking":     "Ethical Hacking — TCM Security YouTube",
    "CEH":                 "CEH Prep — EC-Council (ec-council.org)",
    "Penetration Testing": "Pentesting — TryHackMe (Free tier)",
    "Arduino":             "Arduino Tutorials — arduino.cc (Free)",
    "IoT":                 "IoT Fundamentals — Cisco NetAcad (Free)",
    "Embedded C":          "Embedded C — Udemy",
    "Agile":               "Agile Fundamentals — Atlassian (Free)",
    "Scrum":               "Scrum Guide — scrumguides.org (Free)",
    "Project Management":  "Google PM Certificate — Coursera",
    "Business Analysis":   "BA Fundamentals — Udemy",
    "Financial Analysis":  "Financial Analysis — CFI (Free)",
    "Accounting":          "Accounting Basics — AccountingCoach (Free)",
    "Digital Marketing":   "Digital Marketing — Google Garage (Free)",
    "SEO":                 "SEO Starter Guide — Google Search Central",
    "Content Writing":     "Content Writing — HubSpot Academy (Free)",
    "Copywriting":         "Copywriting Course — AWAI",
    "Communication":       "Communication Skills — Coursera",
    "Leadership":          "Leadership — LinkedIn Learning",
    "Recruitment":         "HR Fundamentals — SHRM",
    "Counseling":          "Counseling Skills — Coursera",
    "Teaching":            "Teaching Skills — edX (Free)",
    "Research":            "Research Methods — Coursera",
    "R":                   "R Programming — Coursera (Free audit)",
    "Scala":               "Scala Tutorial — scala-lang.org (Free)",
    "Data Science":        "Data Science — IBM on Coursera",
    "NLP":                 "NLP with Python — fast.ai (Free)",
    "Computer Vision":     "Computer Vision — fast.ai (Free)",
    "Keras":               "Keras Documentation — keras.io (Free)",
    "scikit-learn":        "scikit-learn Tutorial — scikit-learn.org",
    "Data Visualization":  "Data Viz — Observable (Free)",
    "C++":                 "C++ Tutorial — learncpp.com (Free)",
    "Java":                "Java Tutorial — MOOC.fi (Free)",
    "Kotlin":              "Kotlin — kotlinlang.org (Free)",
    "Swift":               "Swift — Apple Developer (Free)",
    "React Native":        "React Native — reactnative.dev (Free)",
    "SAP":                 "SAP Learning Hub — SAP (Free tier)",
    "CRM":                 "CRM Fundamentals — HubSpot Academy (Free)",
    "Tally":               "Tally ERP — TallyHelp (Free)",
    "MS Office":           "Microsoft Office — Microsoft Learn (Free)",
    "Payroll":             "Payroll Fundamentals — SHRM",
    "Psychology":          "Intro Psychology — Coursera (Free audit)",
    "Empathy":             "Emotional Intelligence — Coursera",
    "Mentoring":           "Mentoring Skills — LinkedIn Learning",
    "Prototyping":         "Prototyping — Figma Academy (Free)",
    "Wireframing":         "Wireframing — Balsamiq Docs (Free)",
}

# ── Load model & parser ───────────────────────────────────────────────────────
@st.cache_resource(show_spinner="Loading AI model...")
def load_predictor():
    from ml.predictor import CareerPredictor
    return CareerPredictor()

@st.cache_resource(show_spinner=False)
def load_parser():
    from ml.resume_parser import ResumeParser
    return ResumeParser()

try:
    predictor = load_predictor()
    parser    = load_parser()
except Exception as exc:
    st.error(f"Model not ready. {exc}")
    st.info("Run `python ml/train_model.py` from the project root, then refresh.")
    st.stop()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        '<p style="font-size:1.3rem;font-weight:800;color:#FFFFFF;'
        'margin-bottom:0.2rem;">AI Career Coach</p>',
        unsafe_allow_html=True
    )
    st.markdown("---")
    # st.page_link("main.py",                  label="  Home",          icon="🏠")
    # st.page_link("pages/1_Form_Input.py",    label="  Manual Input",  icon="📋")
    # st.page_link("pages/2_Resume_Upload.py", label="  Resume Upload", icon="📄")
    # st.markdown("---")
    # with st.expander("About the Model"):
    #     st.markdown("""
    #     **Random Forest Classifier** trained on
    #     **8,000 student profiles** across 25 career paths.

    #     300 decision trees vote on the best career match.

    #     **Accuracy: 84.88%** on held-out test data.

    #     *Fully offline — no external APIs.*
    #     """)

# ── Page header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
  <div class="page-title">Resume-Based Career Prediction</div>
  
</div>
""", unsafe_allow_html=True)

# ── Upload instructions ───────────────────────────────────────────────────────
# st.markdown("""
# <div class="info-card">
#   <div class="info-card-title">How Resume Parsing Works</div>
#   <ul>
#     <li>Upload a <strong>PDF</strong> or <strong>TXT</strong> resume (max 10 MB)</li>
#     <li>The parser scans for <strong>100+ skills</strong> using word-boundary regex matching</li>
#     <li>Your <strong>GPA / CGPA</strong> is extracted automatically if mentioned</li>
#     <li>Extracted skills feed directly into the <strong>Random Forest model</strong> (300 trees)</li>
#     <li>No data leaves your machine — fully <strong>offline and private</strong></li>
#   </ul>
# </div>
# """, unsafe_allow_html=True)

# ── File uploader ─────────────────────────────────────────────────────────────
uploaded = st.file_uploader(
    "Upload your resume (PDF or TXT)",
    type=["pdf", "txt"],
    help="PDF files are parsed with pdfminer.six; TXT files are read directly.",
    key=st.session_state.get("uploader_key", "uploader"),
)

# ── Process uploaded file ─────────────────────────────────────────────────────
if uploaded is not None:
    file_bytes = uploaded.read()
    ext = uploaded.name.rsplit(".", 1)[-1].lower()

    with st.spinner("Parsing resume..."):
        raw_text = parser.parse_pdf(file_bytes) if ext == "pdf" else parser.parse_txt(file_bytes)

    if not raw_text.strip():
        st.error("Could not extract text from this file. "
                 "Make sure the PDF is not scanned/image-only, or try a TXT version.")
        st.stop()

    info          = parser.extract_all_info(raw_text)
    skills_found  = info["skills"]
    gpa_raw       = info["gpa"]
    skills_by_cat = info["skills_by_category"]

    gpa_pct = predictor.convert_gpa_to_percentage(gpa_raw) if gpa_raw else 70.0
    edu     = info.get("education_level", "Bachelor's")
    spec    = info.get("specialization",  "Computer Science")

    if st.session_state.get("resume_filename") != uploaded.name:
        with st.spinner("Running Random Forest predictions..."):
            result = predictor.predict({
                "Education Level": edu,
                "Specialization":  spec,
                "Skills":          ", ".join(skills_found),
                "Certifications":  "no certification",
                "CGPA/Percentage": gpa_pct,
            })
        st.session_state["resume_result"]   = result
        st.session_state["resume_skills"]   = skills_found
        st.session_state["resume_gpa_raw"]  = gpa_raw
        st.session_state["resume_gpa_pct"]  = gpa_pct
        st.session_state["resume_by_cat"]   = skills_by_cat
        st.session_state["resume_edu"]      = edu
        st.session_state["resume_spec"]     = spec
        st.session_state["resume_filename"] = uploaded.name

# ── Show results ──────────────────────────────────────────────────────────────
if "resume_result" in st.session_state:
    result        = st.session_state["resume_result"]
    skills_found  = st.session_state["resume_skills"]
    gpa_raw       = st.session_state["resume_gpa_raw"]
    gpa_pct       = st.session_state["resume_gpa_pct"]
    skills_by_cat = st.session_state["resume_by_cat"]
    edu           = st.session_state["resume_edu"]
    spec          = st.session_state["resume_spec"]

    # ── Extracted skills ──────────────────────────────────────────────────────
    st.markdown("---")
    col_skills, col_gpa = st.columns([3, 1], gap="large")

    with col_skills:
        st.markdown(
            f'<div class="skills-panel">'
            f'<div class="skills-panel-title">Skills Extracted — {len(skills_found)} found</div>',
            unsafe_allow_html=True,
        )
        if skills_found:
            chips = "".join(f'<span class="skill-chip">{s}</span>' for s in skills_found)
            st.markdown(chips + "</div>", unsafe_allow_html=True)
        else:
            st.markdown(
                '<p style="color:#A89EFF;font-size:0.9rem;">No recognised skills found. '
                'Try the Manual Input form instead.</p></div>',
                unsafe_allow_html=True,
            )

    with col_gpa:
        if gpa_raw is not None:
            st.markdown(
                f'<div class="gpa-box">'
                f'<div class="gpa-box-label">GPA / CGPA Detected</div>'
                f'<div class="gpa-box-value">{gpa_raw}</div>'
                f'<div style="font-size:0.8rem;color:#00D4AA;">= {gpa_pct:.0f}% equivalent</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        else:
            st.info("No GPA detected — using default 70%")

    # ── Skills by category ────────────────────────────────────────────────────
    filled_cats = {cat: s for cat, s in skills_by_cat.items() if s}
    if filled_cats:
        with st.expander(f"Skills by Category ({len(filled_cats)} categories matched)"):
            cat_cols = st.columns(3, gap="medium")
            for i, (cat, cat_skills) in enumerate(filled_cats.items()):
                with cat_cols[i % 3]:
                    st.markdown(f"**{cat}**")
                    chips = "".join(
                        f'<span class="skill-chip-cat">{s}</span>' for s in cat_skills
                    )
                    st.markdown(chips, unsafe_allow_html=True)
                    st.markdown("<br>", unsafe_allow_html=True)

    if not skills_found:
        st.warning("No skills were extracted. Consider using the Manual Input form instead.")
        st.stop()

    st.info(
        f"Auto-detected: **{edu}** | **{spec}** — "
        "For better accuracy use the Manual Input page"
    )

    # ── Career predictions ────────────────────────────────────────────────────
    top3   = result["top_careers"]
    scores = result["confidence_scores"]
    all_p  = result["all_predictions"]

    st.markdown("""
    <div class="result-header">
      <div class="result-header-text">Your Career Predictions</div>
    </div>
    """, unsafe_allow_html=True)

    rank_labels = ["1st Match", "2nd Match", "3rd Match"]
    c1, c2, c3  = st.columns(3, gap="medium")

    for col, rank, career, score in zip([c1, c2, c3], rank_labels, top3, scores):
        score_color = (
            "#00D4AA" if score > 40 else
            "#FFA500" if score >= 20 else
            "#FF6B6B"
        )
        with col:
            st.markdown(f"""
            <div class="career-card">
                <div class="career-rank">{rank}</div>
                <div class="career-name">{career}</div>
                <div class="career-score" style="color:{score_color};">{score:.1f}%</div>
                <div class="career-label">confidence score</div>
            </div>
            """, unsafe_allow_html=True)
            st.progress(min(score / 100, 1.0))

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Top 10 bar chart ──────────────────────────────────────────────────────
    top10 = sorted(all_p.items(), key=lambda x: x[1], reverse=True)[:10]
    top10_sorted = list(reversed(top10))

    bar_colors = [
        "#00D4AA" if v > 40 else
        "#6C63FF" if v >= 10 else
        "#3A3A5C"
        for _, v in top10_sorted
    ]

    fig = go.Figure(go.Bar(
        x=[v for _, v in top10_sorted],
        y=[k for k, _ in top10_sorted],
        orientation="h",
        marker_color=bar_colors,
        text=[f"{v:.1f}%" for _, v in top10_sorted],
        textposition="outside",
        textfont=dict(color="#FFFFFF", size=12),
        hovertemplate="<b>%{y}</b><br>Match: %{x:.2f}%<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="Top 10 Career Matches", font=dict(color="#FFFFFF", size=16)),
        xaxis=dict(
            title="Match Score (%)",
            title_font=dict(color="#E0E0E0"),
            tickfont=dict(color="#E0E0E0"),
            showgrid=False,
            zeroline=False,
        ),
        yaxis=dict(
            tickfont=dict(color="#FFFFFF", size=12),
            showgrid=False,
        ),
        plot_bgcolor="#1E1E2E",
        paper_bgcolor="#1E1E2E",
        height=400,
        margin=dict(l=200, r=80, t=50, b=40),
        font=dict(family="Inter, sans-serif"),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ── Skill gap ─────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### Skill Gap Analysis and Course Suggestions")
    st.write("Based on skills typically required for each recommended career.")

    user_lower = {s.lower() for s in skills_found}

    for career in top3:
        required = predictor.meta["skills_per_career"].get(career, [])
        have     = [s for s in required if s.lower() in user_lower]
        missing  = result["skill_gap"].get(career, [])

        with st.expander(f"Career: {career} — Skill Gap ({len(have)} matching, {len(missing)} to learn)"):

            # ── Skills you have — inline green pills ──────────────────────────
            st.markdown("**Skills you already have:**")
            if have:
                pills_html = "".join(
                    f'<span style="background:#00D4AA20; color:#00D4AA; border:1px solid #00D4AA; '
                    f'padding:3px 10px; border-radius:20px; margin:3px; '
                    f'display:inline-block; font-size:13px">✓ {skill}</span>'
                    for skill in have
                )
                st.markdown(f'<div style="margin-bottom:12px">{pills_html}</div>',
                            unsafe_allow_html=True)
            else:
                st.caption("None of your resume skills matched this career's top requirements.")

            # ── Skills to learn — 2-column grid ──────────────────────────────
            if missing:
                st.markdown("**Skills to learn:**")
                col_a, col_b = st.columns(2)
                for i, skill in enumerate(missing):
                    course = COURSES.get(skill) or COURSES.get(skill.title()) or (
                        f"Search '{skill} tutorial' on YouTube"
                    )
                    card_html = (
                        f'<div style="background:#2A2A3E; padding:10px; border-radius:8px; '
                        f'margin:4px 0; border-left:3px solid #FF6B6B">'
                        f'<span style="color:#FF6B6B; font-weight:600">{skill}</span><br>'
                        f'<span style="color:#888; font-size:12px">{course}</span>'
                        f'</div>'
                    )
                    if i % 2 == 0:
                        col_a.markdown(card_html, unsafe_allow_html=True)
                    else:
                        col_b.markdown(card_html, unsafe_allow_html=True)
            else:
                st.success("Great match! Your resume already covers the key skills for this career.")

    # ── 90-Day Upskilling Roadmap ─────────────────────────────────────────────
    st.markdown("---")
    st.markdown("## Your 90-Day Upskilling Roadmap")
    selected_career = st.selectbox("Select a career to generate roadmap for:", top3)
    missing_skills = result["skill_gap"].get(selected_career, [])
    if missing_skills:
            roadmap = generate_roadmap(missing_skills, selected_career)
            if roadmap:
                rows_html = ""
                for i, item in enumerate(roadmap):
                    bg = "#2A2A3E" if i % 2 == 0 else "#1E1E2E"
                    rows_html += (
                        f'<tr style="background:{bg};">'
                        f'<td style="padding:8px;border-bottom:1px solid #3A3A5C;">Weeks {item["week_start"]}–{item["week_end"]}</td>'
                        f'<td style="padding:8px;border-bottom:1px solid #3A3A5C;color:#A89EFF;font-weight:600">{item["skill"]}</td>'
                        f'<td style="padding:8px;border-bottom:1px solid #3A3A5C;">{item["task"]}</td>'
                        f'<td style="padding:8px;border-bottom:1px solid #3A3A5C;color:#00D4AA;">{item["hours"]} hrs</td>'
                        f'<td style="padding:8px;border-bottom:1px solid #3A3A5C;">{item["resource"]}</td>'
                        f'<td style="padding:8px;border-bottom:1px solid #3A3A5C;color:#FFB347;">{item["milestone"]}</td>'
                        f'</tr>'
                    )
                table_html = (
                    '<table style="width:100%;border-collapse:collapse;'
                    'color:#E0E0E0;background:#1E1E2E;margin-top:12px;">'
                    '<thead><tr style="background:#6C63FF;">'
                    '<th style="padding:10px;text-align:left;color:white;">Week Range</th>'
                    '<th style="padding:10px;text-align:left;color:white;">Skill</th>'
                    '<th style="padding:10px;text-align:left;color:white;">Task</th>'
                    '<th style="padding:10px;text-align:left;color:white;">Hours</th>'
                    '<th style="padding:10px;text-align:left;color:white;">Free Resource</th>'
                    '<th style="padding:10px;text-align:left;color:white;">Milestone</th>'
                    '</tr></thead>'
                    f'<tbody>{rows_html}</tbody>'
                    '</table>'
                )
                st.markdown(table_html, unsafe_allow_html=True)
                st.markdown(
                    f'<p style="color:#00D4AA;margin-top:12px;">Complete this roadmap '
                    f'in 90 days to become career-ready for <strong>{selected_career}'
                    f'</strong></p>',
                    unsafe_allow_html=True
                )
            else:
                st.info("No roadmap available for the selected career.")
    else:
        st.success("You already have the key skills! Focus on building projects.")

    # ── Upload another ────────────────────────────────────────────────────────
    st.markdown("---")
    col_btn, _ = st.columns([1, 3])
    with col_btn:
        if st.button("Upload Another Resume"):
            new_key = str(time.time())
            st.session_state.clear()
            st.session_state["uploader_key"] = new_key
            st.rerun()

