import streamlit as st
import textwrap
from SRC.resume_parser import extract_uploaded_resume
from SRC.text_processing import clean_text
from SRC.skill_extractor import extract_skills
from SRC.internship_parser import parse_internship_description
from SRC.skill_gap_analyzer import analyze_skill_gap
from SRC.matching_engine import (
    calculate_match_score,
    calculate_combined_score
)


st.set_page_config(
    page_title="SkillBridge 2.0",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

/* Main typography */
body, .stApp {
    font-family: 'Manrope', sans-serif;
}

/* Headings */
h1, h2, h3, h4, h5, h6 {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.7px;
}

/* Form elements */
input, textarea, button {
    font-family: 'Manrope', sans-serif !important;
}

/* Headings */
h1, h2, h3, h4, h5, h6 {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.7px;
}

/* Form elements */
input, textarea, button, label {
    font-family: 'Manrope', sans-serif !important;
}

/* Subtle hover interactions */
.metric-card,
.glass-panel,
.coverage-card,
.hero-glass {
    transition: transform 0.3s ease,
                border-color 0.3s ease,
                box-shadow 0.3s ease;
}

.metric-card:hover,
.glass-panel:hover,
.coverage-card:hover {
    transform: translateY(-4px);
    border-color: rgba(167, 139, 250, 0.35);
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.22);
}

/* Sidebar navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 10px 14px;
    border-radius: 12px;
    margin-bottom: 6px;
    transition: all 0.25s ease;
    border: 1px solid transparent;
}

/* Hover effect */
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(167, 139, 250, 0.10);
    border-color: rgba(167, 139, 250, 0.20);
    transform: translateX(4px);
}

/* Selected navigation item */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: rgba(167, 139, 250, 0.15);
    border: 1px solid rgba(167, 139, 250, 0.30);
    box-shadow: 0 0 18px rgba(167, 139, 250, 0.08);
}

/* Premium comparison table */
[data-testid="stDataFrame"] {
    border: 1px solid rgba(167, 139, 250, 0.20);
    border-radius: 16px;
    overflow: hidden;
    background: rgba(255, 255, 255, 0.035);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
}

/* Table toolbar */
[data-testid="stDataFrame"] [data-testid="stToolbar"] {
    background: rgba(255, 255, 255, 0.04);
}

/* Preserve Streamlit icons */
[data-testid="stIconMaterial"],
[data-testid="stIconMaterial"] span,
.material-symbols-rounded {
    font-family: 'Material Symbols Rounded' !important;
    font-weight: normal !important;
    font-style: normal !important;
}

/* =========================================
   1. GLOBAL BACKGROUND
========================================= */

.stApp {
    background:
        radial-gradient(
            ellipse at 15% 20%,
            rgba(130, 80, 255, 0.25),
            transparent 40%
        ),
        radial-gradient(
            ellipse at 85% 75%,
            rgba(210, 255, 114, 0.12),
            transparent 35%
        ),
        radial-gradient(
            ellipse at 50% 50%,
            rgba(255, 117, 143, 0.10),
            transparent 45%
        ),
        #100E18;

    color: #F8F6FF;
}


/* =========================================
   2. MAIN CONTENT AREA
========================================= */

.block-container {
    max-width: 1250px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}


/* =========================================
   3. TYPOGRAPHY
========================================= */

h1, h2, h3, h4 {
    color: #F8F6FF !important;
    font-weight: 700 !important;
}

p, label, span {
    color: #DDD8EA;
}

.stCaption {
    color: #AAA4BC !important;
}


/* =========================================
   4. SIDEBAR GLASS EFFECT
========================================= */

section[data-testid="stSidebar"] {
    background: rgba(25, 20, 38, 0.55) !important;

    backdrop-filter: blur(18px) saturate(180%);
    -webkit-backdrop-filter: blur(18px) saturate(180%);

    border-right: 1px solid rgba(255, 255, 255, 0.12);
}

section[data-testid="stSidebar"] > div {
    background: transparent !important;
}


/* =========================================
   5. METRIC CARDS
========================================= */

div[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.035);

    backdrop-filter: blur(12px) saturate(180%);
    -webkit-backdrop-filter: blur(12px) saturate(180%);

    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 18px;

    padding: 18px;

    box-shadow:
        0 8px 32px rgba(0, 0, 0, 0.25),
        inset 0 1px 1px rgba(255, 255, 255, 0.10);

    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);

    background: rgba(255, 255, 255, 0.065);

    border-color: rgba(167, 139, 250, 0.45);

    box-shadow:
        0 12px 35px rgba(167, 139, 250, 0.12);
}

div[data-testid="stMetricValue"] {
    color: #D2FF72 !important;
    font-weight: 800;
}

div[data-testid="stMetricLabel"] {
    color: #AAA4BC !important;
}


/* =========================================
   6. REUSABLE GLASS PANEL
========================================= */

/* =========================================
   PREMIUM GLASSMORPHISM
========================================= */

.hero-glass {
    background: rgba(255, 255, 255, 0.035) !important;

    backdrop-filter: blur(8px) saturate(190%);
    -webkit-backdrop-filter: blur(8px) saturate(190%);

    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 24px;

    padding: 42px;

    box-shadow:
        0 8px 40px rgba(0, 0, 0, 0.25),
        inset 0 1px 1px rgba(255, 255, 255, 0.15);

    position: relative;
    overflow: hidden;
}

.hero-glass::before {
    content: "";
    position: absolute;
    inset: 0;

    background: linear-gradient(
        120deg,
        rgba(255,255,255,0.12),
        transparent 35%,
        transparent 75%,
        rgba(167,139,250,0.08)
    );

    pointer-events: none;
}

.hero-glass h1,
.hero-glass p,
.hero-glass div {
    position: relative;
    z-index: 1;
}


/* RESUME GLASS PANEL */

.st-key-resume_panel {
    background: rgba(255,255,255,0.035) !important;

    backdrop-filter: blur(12px) saturate(180%);
    -webkit-backdrop-filter: blur(12px) saturate(180%);

    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 20px;

    padding: 22px;

    box-shadow: 0 8px 32px rgba(0,0,0,0.22);
}


/* INTERNSHIP GLASS PANEL */

.st-key-internship_panel {
    background: rgba(255,255,255,0.035) !important;

    backdrop-filter: blur(12px) saturate(180%);
    -webkit-backdrop-filter: blur(12px) saturate(180%);

    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 20px;

    padding: 22px;

    box-shadow: 0 8px 32px rgba(0,0,0,0.22);
}


/* IMPROVED TEXT AREA */

div[data-testid="stTextArea"] textarea {
    background: rgba(255,255,255,0.035) !important;

    color: #F8F6FF !important;

    border: 1px solid rgba(255,255,255,0.16) !important;

    border-radius: 14px !important;

    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
}


/* IMPROVED UPLOADER */

div[data-testid="stFileUploader"] section {
    background: rgba(255,255,255,0.035) !important;

    border: 1px dashed rgba(255,255,255,0.25) !important;

    border-radius: 14px !important;
}

.glass-panel:hover {
    background: rgba(255, 255, 255, 0.07);

    border-color: rgba(167, 139, 250, 0.4);

    transform: translateY(-4px);

    box-shadow:
        0 12px 40px rgba(167, 139, 250, 0.12);
}


/* =========================================
   7. GLASS REFLECTION
========================================= */

.glass-panel::before {
    content: "";

    position: absolute;
    top: 0;
    left: 0;

    width: 100%;
    height: 100%;

    background: linear-gradient(
        135deg,
        rgba(255, 255, 255, 0.10),
        transparent 35%,
        transparent 70%,
        rgba(167, 139, 250, 0.04)
    );

    pointer-events: none;
}


/* =========================================
   8. BUTTONS
========================================= */

/* PREMIUM ANALYZE BUTTON */

.stButton > button {
    width: 100%;

    background: linear-gradient(
        110deg,
        #A78BFA,
        #8B5CF6,
        #A78BFA
    );

    background-size: 200% 100%;

    color: #FFFFFF !important;

    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 14px;

    padding: 0.85rem 1.5rem;

    font-size: 16px;
    font-weight: 750;

    box-shadow:
        0 5px 20px rgba(139,92,246,0.25);

    transition: all 0.3s ease;
}

.stButton > button:hover {
    background-position: 100% 0;

    transform: translateY(-3px);

    box-shadow:
        0 8px 30px rgba(167,139,250,0.4);

    border-color: rgba(255,255,255,0.5);
}

.stButton > button:active {
    transform: scale(0.98);
}


/* =========================================
   9. TEXT INPUTS
========================================= */

.stTextInput input,
.stTextArea textarea {
    background: rgba(255, 255, 255, 0.045) !important;

    color: #F8F6FF !important;

    border: 1px solid rgba(255, 255, 255, 0.15) !important;

    border-radius: 12px !important;

    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #A78BFA !important;

    box-shadow:
        0 0 0 2px rgba(167, 139, 250, 0.15) !important;
}


/* =========================================
   10. FILE UPLOADER
========================================= */

div[data-testid="stFileUploader"] {
    background: rgba(255, 255, 255, 0.035);

    border: 1px dashed rgba(255, 255, 255, 0.25);

    border-radius: 16px;

    padding: 12px;

    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
}


/* =========================================
   11. SELECT BOXES
========================================= */

div[data-baseweb="select"] > div {
    background: rgba(255, 255, 255, 0.045) !important;

    border: 1px solid rgba(255, 255, 255, 0.15) !important;

    border-radius: 12px !important;
}


/* =========================================
   12. DATAFRAMES
========================================= */

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(255, 255, 255, 0.12);

    border-radius: 14px;

    overflow: hidden;
}

/* SKILL BADGES */

.skill-badge {
    display: inline-block;
    padding: 9px 16px;
    border-radius: 30px;
    margin: 5px;

    font-size: 13px;
    font-weight: 650;

    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);

    transition: all 0.25s ease;
}

.skill-badge:hover {
    transform: translateY(-3px);
}

.matched-badge {
    color: #D2FF72;
    background: rgba(210, 255, 114, 0.09);
    border: 1px solid rgba(210, 255, 114, 0.3);
}

.missing-badge {
    color: #FF8FA3;
    background: rgba(255, 117, 143, 0.09);
    border: 1px solid rgba(255, 117, 143, 0.3);
}

.resume-badge {
    color: #C4A7FF;
    background: rgba(167, 139, 250, 0.10);
    border: 1px solid rgba(167, 139, 250, 0.3);
}

/* COMPATIBILITY REPORT HEADER */

.report-header {
    background: linear-gradient(
        110deg,
        rgba(167, 139, 250, 0.13),
        rgba(255, 255, 255, 0.025),
        rgba(210, 255, 114, 0.045)
    );

    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 18px;

    padding: 22px 26px;
    margin: 25px 0 20px 0;

    backdrop-filter: blur(12px) saturate(180%);
    -webkit-backdrop-filter: blur(12px) saturate(180%);

    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.18);
}

.report-header h2 {
    color: #F8F6FF;
    font-size: 25px;
    margin: 0;
}

.report-header p {
    color: #AAA4BC;
    font-size: 14px;
    margin: 7px 0 0 0;
}

/* Premium Skill Coverage Card */
.coverage-card {
    background: rgba(255, 255, 255, 0.045);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 18px;
    padding: 20px 22px;
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
}

.coverage-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
    color: #DDD8EA;
}

.coverage-top strong {
    color: #D2FF72;
    font-size: 22px;
}

.coverage-track {
    height: 10px;
    width: 100%;
    background: rgba(255, 255, 255, 0.09);
    border-radius: 99px;
    overflow: hidden;
}

.coverage-fill {
    height: 100%;
    background: linear-gradient(90deg, #A78BFA, #D2FF72);
    border-radius: 99px;
    box-shadow: 0 0 15px rgba(167, 139, 250, 0.4);
    transition: width 0.8s ease;
}

.coverage-card p {
    color: #AAA4BC;
    font-size: 13px;
    margin: 12px 0 0;
}

/* =========================================
   13. EXPANDERS
========================================= */

div[data-testid="stExpander"] {
    background: rgba(255, 255, 255, 0.035);

    border: 1px solid rgba(255, 255, 255, 0.12);

    border-radius: 14px;

    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
}


/* =========================================
   14. DIVIDERS
========================================= */

hr {
    border-color: rgba(255, 255, 255, 0.12) !important;
}


/* =========================================
   15. ANIMATIONS
========================================= */

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(12px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.block-container {
    animation: fadeIn 0.7s ease;
}


/* =========================================
   16. SCROLLBAR
========================================= */

::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #100E18;
}

::-webkit-scrollbar-thumb {
    background: rgba(167, 139, 250, 0.45);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #A78BFA;
}


/* =========================================
   17. RESPONSIVE DESIGN
========================================= */

@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}


/* =========================================
   18. REDUCED MOTION
========================================= */

@media (prefers-reduced-motion: reduce) {
    * {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)

# Sidebar Navigation

st.sidebar.markdown("""
<div style="
    padding: 12px 0 20px 0;
    text-align: center;
">
    <h2 style="
        background: linear-gradient(90deg, #A78BFA, #D2FF72);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 27px;
        font-weight: 900;
        letter-spacing: 1px;
        margin: 0;
    ">
        SKILLBRIDGE.
    </h2>
    <p style="
        color: #AAA4BC;
        font-size: 11px;
        letter-spacing: 2px;
        margin-top: 5px;
    ">
        YOUR CAREER COMPANION
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

selected_page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "📊 Skill Analysis",
        "🎯 Internship Matching",
        "ℹ️ About"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption("SkillBridge 2.0 | Built with Python")

if selected_page == "🏠 Dashboard":

        # HERO SECTION

    hero_html = """
<div class="hero-glass">
<div style="color:#D2FF72; font-size:13px; font-weight:800; letter-spacing:3px; margin-bottom:22px;">
YOUR CAREER. YOUR NEXT MOVE.
</div>
<h1 style="color:#F8F6FF; font-size:46px; font-weight:800; margin:0;">
SkillBridge <span style="color:#D2FF72;">2.0</span>
</h1>
<p style="color:#C4B6D9; font-size:17px; margin-top:18px; margin-bottom:5px;">
Discover your strengths. Identify skill gaps. Find internships that move your career forward.
</p>
</div>
"""

    st.markdown(hero_html, unsafe_allow_html=True)


    st.write("")


    # RESUME AND INTERNSHIP SECTIONS

    col1, col2 = st.columns(2, gap="large")


    with col1:

        with st.container(key="resume_panel"):

            st.subheader("📄 Your Resume")

            resume_file = st.file_uploader(
                "Upload your resume (PDF)",
                type=["pdf"]
            )

            st.caption(
                "Upload your latest resume in PDF format."
            )


    with col2:

        with st.container(key="internship_panel"):

            st.subheader("💼 Internship Details")

            internship_description = st.text_area(
                "Paste internship description",
                height=200,
                placeholder="Paste the internship requirements, responsibilities and required skills here..."
            )


    # Analyze button
    if st.button("Analyze Match"):

        if resume_file is None:
            st.warning("Please upload your resume.")

        elif not internship_description.strip():
            st.warning("Please enter an internship description.")

        else:

            # Extract resume text
            resume_text = extract_uploaded_resume(
                resume_file.getvalue()
            )

            # Clean resume
            cleaned_resume = clean_text(resume_text)

            # Extract resume skills
            resume_skills = extract_skills(cleaned_resume)

            # Store resume information for other pages
            st.session_state.resume_text = resume_text
            st.session_state.resume_skills = resume_skills

            # Extract internship skills
            required_skills = parse_internship_description(
                internship_description
            )

            # Analyze skill gap
            matched, missing, percentage = analyze_skill_gap(
                resume_skills,
                required_skills
            )

            # Calculate similarity
            match_score = calculate_match_score(
                resume_text,
                internship_description
            )

            combined_score = calculate_combined_score(
                percentage,
                match_score
            )

            st.session_state.analysis_results = {
                "resume_skills": resume_skills,
                "required_skills": required_skills,
                "matched": matched,
                "missing": missing,
                "percentage": percentage,
                "match_score": match_score,
                "combined_score": combined_score
            }

        # Display results
            st.success("Analysis Completed!")

            st.markdown("""
            <div class="report-header">
                <h2>✦ Your Compatibility Report</h2>
                <p>Here's how well your profile aligns with the internship requirements.</p>
            </div>
            """, unsafe_allow_html=True)

            # Three score cards
            score1, score2, score3 = st.columns(3)

            with score1:
                st.metric(
                    "⚡ Overall Compatibility",
                    f"{combined_score}%"
                )

            with score2:
                st.metric(
                    "🎯 Skill Match",
                    f"{percentage:.2f}%"
                )

            with score3:
                st.metric(
                    "🧠 Text Similarity",
                    f"{match_score}%"
                )

            st.markdown("### Your Skill Coverage")

            coverage_width = max(0, min(100, percentage))

            coverage_html = textwrap.dedent(f"""
            <div class="coverage-card">
            <div class="coverage-top">
            <span>Required Skills Matched</span>
            <strong>{percentage:.2f}%</strong>
            </div>
            <div class="coverage-track">
            <div class="coverage-fill" style="width: {coverage_width}%;"></div>
            </div>
            <p>You match {percentage:.2f}% of the required skills.</p>
            </div>
            """).strip()

            st.markdown(coverage_html, unsafe_allow_html=True)

            st.divider()

            # Skills breakdown
            st.markdown("## Skill Gap Analysis")

            left, right = st.columns(2, gap="large")

            with left:
                st.markdown("""
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
                    <div style="width: 11px; height: 11px; background-color: #C6FF3D; border-radius: 50%;"></div>
                    <span style="color: #F5F0FF; font-size: 21px; font-weight: 700;">Matched Skills</span>
                </div>
                """, unsafe_allow_html=True)

                if matched:
                    badges = ""

                    for skill in matched:
                        badges += f'<span class="skill-badge matched-badge">{skill}</span>'

                    st.markdown(badges, unsafe_allow_html=True)

                else:
                    st.write("No matched skills found.")

            with right:
                st.markdown("""
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
                    <div style="width: 11px; height: 11px; background-color: #FF6B6B; border-radius: 50%;"></div>
                    <span style="color: #F5F0FF; font-size: 21px; font-weight: 700;">Missing Skills</span>
                </div>
                """, unsafe_allow_html=True)

                if missing:
                    badges = ""

                    for skill in missing:
                        for skill in missing:
                            badges += f'<span class="skill-badge missing-badge">{skill}</span>'
                    st.markdown(badges, unsafe_allow_html=True)
                else:
                    st.write("No missing skills! Great job.")

            st.divider()

            st.markdown("### 📚 Skills Detected in Your Resume")

            badges = ""

            for skill in resume_skills:
                for skill in resume_skills:
                    badges += f'<span class="skill-badge resume-badge">{skill}</span>'

            st.markdown(badges, unsafe_allow_html=True)

elif selected_page == "📊 Skill Analysis":

    st.title("📊 Skill Analysis")
    st.write("Understand your strengths and identify areas for improvement.")

    if "analysis_results" in st.session_state:

        results = st.session_state.analysis_results

        st.subheader("Your Skill Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Resume Skills",
                len(results["resume_skills"])
            )

        with col2:
            st.metric(
                "Matched Skills",
                len(results["matched"])
            )

        with col3:
            st.metric(
                "Missing Skills",
                len(results["missing"])
            )

        st.divider()

        st.subheader("Skills You Already Have")

        if results["matched"]:
            st.write(", ".join(results["matched"]))
        else:
            st.write("No matching skills found.")

        st.subheader("Skills You Should Learn")

        if results["missing"]:
            st.write(", ".join(results["missing"]))
        else:
            st.success("You have all the required skills!")

    else:
        st.info("Please analyze your resume on the Dashboard first.")

elif selected_page == "🎯 Internship Matching":


    st.title("🎯 Internship Comparison")
    st.write("Compare multiple internships and discover which one suits your skills best.")

    if "resume_text" in st.session_state:

        resume_text = st.session_state.resume_text
        resume_skills = st.session_state.resume_skills

        st.subheader("Enter Internship Descriptions")

        internship1_name = st.text_input(
            "Internship 1 Name",
            placeholder="e.g. Python Developer Intern"
        )

        internship2_name = st.text_input(
            "Internship 2 Name",
            placeholder="e.g. Data Analyst Intern"
        )

        internship3_name = st.text_input(
            "Internship 3 Name",
            placeholder="e.g. Machine Learning Intern"
        )

        internship1 = st.text_area(
            "Internship 1",
            height=130,
            placeholder="Paste the first internship description..."
        )

        internship2 = st.text_area(
            "Internship 2",
            height=130,
            placeholder="Paste the second internship description..."
        )

        internship3 = st.text_area(
            "Internship 3",
            height=130,
            placeholder="Paste the third internship description..."
        )

        if st.button("Compare Internships"):
            st.session_state.pop("internship_comparison", None)

            internship_descriptions = [
                (internship1_name.strip() or "Internship 1", internship1),
                (internship2_name.strip() or "Internship 2", internship2),
                (internship3_name.strip() or "Internship 3", internship3)
            ]

            results = []

            for name, description in internship_descriptions :

                if description.strip():

                    required_skills = parse_internship_description(
                        description
                    )

                    matched, missing, percentage = analyze_skill_gap(
                        resume_skills,
                        required_skills
                    )

                    match_score = calculate_match_score(
                        resume_text,
                        description
                    )

                    combined_score = calculate_combined_score(
                        percentage,
                        match_score
                    )

                    results.append({
                        "Internship": name,
                        "Compatibility": combined_score,
                        "Skill Match": percentage,
                        "Text Similarity": match_score,
                        "Matched Skills": matched,
                        "Missing Skills": missing
                    })

            if results:

                results.sort(
                    key=lambda x: x["Compatibility"],
                    reverse=True
                )

                st.session_state.internship_comparison = results

                st.success("Internship comparison completed!")

            else:
                st.warning("Please enter at least one internship description.")

        if "internship_comparison" in st.session_state:

            st.divider()

            st.subheader("🏆 Internship Rankings")

            comparison = st.session_state.internship_comparison

            # Create ranking table
            ranking_data = []

            for index, internship in enumerate(comparison):

                ranking_data.append({
                    "Rank": index + 1,
                    "Internship": internship["Internship"],
                    "Compatibility": f'{internship["Compatibility"]}%'
                })

            st.dataframe(
                ranking_data,
                use_container_width=True,
                hide_index=True
            )

            # Highlight the top recommendation
            best_match = comparison[0]

            st.markdown("## 🌟 Top Recommendation")

            st.success(
                f"Your strongest match is **{best_match['Internship']}** "
                f"with {best_match['Compatibility']}% compatibility!"
            )

            st.write("### Detailed Comparison")

            # Display individual internship details
            for index, internship in enumerate(comparison):

                with st.expander(
                    f"{index + 1}. {internship['Internship']} — "
                    f"{internship['Compatibility']}%"
                ):

                    st.metric(
                        "Skill Match",
                        f"{internship['Skill Match']:.2f}%"
                    )

                    st.metric(
                        "Text Similarity",
                        f"{internship['Text Similarity']}%"
                    )

                    st.write("**Matched Skills**")

                    st.write(
                        ", ".join(internship["Matched Skills"]) or "None"
                    )

                    st.write("**Missing Skills**")

                    st.write(
                        ", ".join(internship["Missing Skills"]) or "None"
                    )

    else:
        st.info("Please upload and analyze your resume on the Dashboard first.")

elif selected_page == "ℹ️ About":
    st.title("ℹ️ About SkillBridge")
    st.write(
        "SkillBridge 2.0 is an intelligent internship "
        "recommendation and skill gap analysis system."
    )    