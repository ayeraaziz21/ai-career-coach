import os
import sys
import streamlit as st

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# ── Page config (must be first Streamlit call) ───────────────────────────────
st.set_page_config(
    page_title="AI Career Coach",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

MODEL_PATH  = os.path.join(os.path.dirname(__file__), "..", "models", "rf_model.pkl")
MODEL_READY = os.path.exists(MODEL_PATH)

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

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #6C63FF, #5A52D5) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.6rem 1.8rem;
    font-weight: 600; font-size: 1rem;
    cursor: pointer;
    width: 100%;
    box-shadow: 0 4px 15px rgba(108,99,255,0.4);
    transition: all 0.25s ease;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #5A52D5, #4840C0) !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(108,99,255,0.55);
}

/* Divider */
hr { border-color: #3A3A5C !important; }

/* Hero banner */
.hero-banner {
    background: linear-gradient(135deg, #2A2A3E 0%, #3A3A5C 60%, #2D2B55 100%);
    border-radius: 16px;
    padding: 3.5rem 3rem;
    text-align: center;
    margin-bottom: 2rem;
    border: 1px solid #3A3A5C;
    box-shadow: 0 8px 32px rgba(0,0,0,0.5);
}
.hero-title {
    font-size: 3.2rem; font-weight: 800;
    color: #FFFFFF; margin: 0 0 0.6rem 0;
    letter-spacing: -1px;
}
.hero-subtitle {
    font-size: 1.25rem; color: #A89EFF;
    margin: 0 0 1.5rem 0; font-weight: 400;
}
.hero-badge {
    display: inline-block;
    background: rgba(0,212,170,0.15);
    border: 1.5px solid #00D4AA;
    color: #00D4AA;
    border-radius: 50px;
    padding: 0.4rem 1.2rem;
    font-size: 0.95rem; font-weight: 600;
}
.hero-badge-error {
    display: inline-block;
    background: rgba(255,107,107,0.15);
    border: 1.5px solid #FF6B6B;
    color: #FF6B6B;
    border-radius: 50px;
    padding: 0.4rem 1.2rem;
    font-size: 0.95rem; font-weight: 600;
}

/* Feature cards */
.feature-card {
    background: #2A2A3E;
    border-radius: 16px;
    padding: 2rem 1.8rem 1.5rem 1.8rem;
    border: 1px solid #3A3A5C;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
    height: 100%;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.feature-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 30px rgba(108,99,255,0.25);
}
.feature-icon  { font-size: 2.8rem; margin-bottom: 0.8rem; }
.feature-title { font-size: 1.4rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0.7rem; }
.feature-desc  { font-size: 0.97rem; color: #A89EFF; line-height: 1.65; margin-bottom: 1.2rem; }
.feature-tag   {
    display: inline-block;
    background: rgba(108,99,255,0.2);
    color: #A89EFF;
    border-radius: 6px;
    padding: 0.2rem 0.7rem;
    font-size: 0.78rem; font-weight: 600; margin-bottom: 1rem;
}

/* Section headers */
.section-header {
    font-size: 1.7rem; font-weight: 700;
    color: #FFFFFF;
    margin: 2rem 0 1.2rem 0; text-align: center;
}
.section-sub {
    font-size: 1rem; color: #A89EFF;
    text-align: center;
    margin-top: -0.8rem; margin-bottom: 1.5rem;
}

/* Step cards */
.step-card {
    background: #2A2A3E;
    border-radius: 14px; padding: 1.5rem 1.2rem;
    text-align: center;
    border: 1px solid #3A3A5C;
    box-shadow: 0 3px 14px rgba(0,0,0,0.25);
    height: 100%;
}
.step-number {
    display: inline-flex; align-items: center; justify-content: center;
    width: 42px; height: 42px;
    background: linear-gradient(135deg, #6C63FF, #5A52D5);
    color: white; border-radius: 50%;
    font-size: 1.1rem; font-weight: 800; margin-bottom: 0.9rem;
}
.step-label { font-size: 1.1rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0.4rem; }
.step-desc  { font-size: 0.88rem; color: #A89EFF; line-height: 1.5; }

/* Stats cards */
.stat-card {
    background: linear-gradient(135deg, #6C63FF, #5A52D5);
    border-radius: 14px; padding: 1.4rem 1rem;
    text-align: center;
    box-shadow: 0 4px 20px rgba(108,99,255,0.35);
}
.stat-number { font-size: 2rem; font-weight: 800; color: #FFFFFF; display: block; }
.stat-label  { font-size: 0.9rem; color: #D4D0FF; margin-top: 0.2rem; }

/* Sidebar badge */
.sidebar-badge {
    background: rgba(108,99,255,0.25);
    border: 1px solid #6C63FF;
    border-radius: 6px;
    padding: 0.25rem 0.6rem;
    font-size: 0.78rem;
    color: #A89EFF !important;
    display: inline-block; margin-top: 0.3rem;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## AI Career Coach")
    st.markdown("---")

    st.markdown("### Navigation")
    st.page_link("main.py",                      label="Home")
    st.page_link("pages/1_Form_Input.py",        label="Manual Input")
    st.page_link("pages/2_Resume_Upload.py",     label="Resume Upload")
    st.markdown("---")

    with st.expander("About the Model"):
        st.markdown("""
        We trained a **Random Forest Classifier** on **8,000 student
        profiles** across 25 career paths.

        The model learned which combinations of skills, education,
        and CGPA lead to which careers. At prediction time, **300
        decision trees each vote** on the best career match — the
        majority wins.

        **Accuracy: 84.88%** on held-out test data.

        *Built entirely offline — no external APIs.*
        """)

    if MODEL_READY:
        st.success("Model Ready")
    else:
        st.error("Model not found. Run `python ml/train_model.py`")

# ── Hero banner ───────────────────────────────────────────────────────────────
badge_html = (
    '<span class="hero-badge">Model Ready — 84.88% Accuracy</span>'
    if MODEL_READY else
    '<span class="hero-badge-error">Model Not Found — Run train_model.py</span>'
)

st.markdown(f"""
<div class="hero-banner">
    <div class="hero-title">AI Career Coach</div>
    <div class="hero-subtitle">
        Discover your ideal career path using Machine Learning
    </div>
    {badge_html}
</div>
""", unsafe_allow_html=True)

# ── Feature cards ─────────────────────────────────────────────────────────────
col_l, col_r = st.columns(2, gap="large")

with col_l:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📋</div>
        <span class="feature-tag">Interactive Form</span>
        <div class="feature-title">Manual Input</div>
        <div class="feature-desc">
            Select your education level, specialization and
            certifications from dropdowns. Search and select
            multiple skills from our complete skill library of
            100+ keywords across 13 categories.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Get Started with Form", key="btn_form"):
        st.switch_page("pages/1_Form_Input.py")

with col_r:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📄</div>
        <span class="feature-tag">AI-Powered Parser</span>
        <div class="feature-title">Resume Upload</div>
        <div class="feature-desc">
            Upload your PDF or TXT resume. The AI automatically
            reads and extracts your skills using keyword matching
            with word-boundary regex — then predicts your best
            career matches instantly.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Upload Your Resume", key="btn_resume"):
        st.switch_page("pages/2_Resume_Upload.py")

# ── How it works ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown('<div class="section-header">How It Works</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Four simple steps from input to career insights</div>',
            unsafe_allow_html=True)

steps = [
    ("1", "Input",   "Fill the form or upload your PDF / TXT resume"),
    ("2", "Extract", "Skills and GPA are extracted automatically"),
    ("3", "Predict", "Random Forest (300 trees) votes on best career"),
    ("4", "Results", "Top 3 careers + confidence scores + skill gaps"),
]

s1, s2, s3, s4 = st.columns(4, gap="medium")
for col, (num, label, desc) in zip([s1, s2, s3, s4], steps):
    with col:
        st.markdown(f"""
        <div class="step-card">
            <div class="step-number">{num}</div>
            <div class="step-label">{label}</div>
            <div class="step-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

# ── Stats bar ─────────────────────────────────────────────────────────────────
st.markdown("---")

m1, m2, m3 = st.columns(3, gap="medium")

for col, icon, number, label in [
    (m1, "🎯", "25",      "Career Paths Covered"),
    (m2, "📊", "84.88%",  "Random Forest Accuracy"),
    (m3, "🧠", "8,000",   "Training Samples"),
]:
    with col:
        st.markdown(f"""
        <div class="stat-card">
            <span style="font-size:1.8rem;">{icon}</span>
            <span class="stat-number">{number}</span>
            <div class="stat-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
