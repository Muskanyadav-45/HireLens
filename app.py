from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from analyzer import analyze
from resume_parser import extract_text

load_dotenv()
st.set_page_config(page_title="AI Resume & JD Analyzer", page_icon="📄", layout="wide")
css = Path(__file__).parent / "assets" / "style.css"
st.markdown(f"<style>{css.read_text()}</style>", unsafe_allow_html=True)


def show_list(items):
    for item in items:
        st.markdown(f"- {item}")
    if not items:
        st.write("Nothing found.")


def show_results(result):
    st.subheader(f"Estimated job match: {result.match_score}/100")
    st.progress(result.match_score / 100)
    st.caption("This is an AI-generated estimate, not an actual recruitment or ATS score.")
    st.info(result.final_assessment)

    skills, profile, improve, interview = st.tabs(["Skills", "Profile and projects", "Improvements", "Interview prep"])
    with skills:
        left, right = st.columns(2)
        with left:
            st.markdown("#### Matching skills")
            for s in result.matching_skills:
                with st.container(border=True):
                    st.markdown(f"**{s.skill}** ({s.basis})")
                    st.write(s.evidence)
        with right:
            st.markdown("#### Missing or underrepresented")
            for s in result.missing_skills:
                with st.container(border=True):
                    st.markdown(f"**{s.skill}**")
                    st.write(s.reason)
    with profile:
        st.markdown("#### Resume summary")
        st.write(result.resume_summary)
        st.markdown("#### Relevant projects and experience")
        show_list(result.relevant_projects_experience)
        st.markdown("#### Technical strengths")
        show_list(result.technical_strengths)
    with improve:
        st.markdown("#### Areas to improve")
        show_list(result.areas_to_improve)
        st.markdown("#### Resume suggestions")
        show_list(result.resume_suggestions)
    with interview:
        show_list(result.interview_tips)


st.title("AI Resume & Job Description Analyzer")
st.write("Empowering job seekers with Generative AI-powered career insights.")
st.warning("Your resume text is sent to the Google Gemini API. Free-tier data may be used by Google "
           "to improve its products, so remove your phone number and address first.")

col1, col2 = st.columns(2)
uploaded = col1.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = col2.text_area("Paste the job description", height=220)

if st.button("Analyze Resume", type="primary", use_container_width=True):
    st.session_state.pop("result", None)
    if uploaded is None:
        st.error("Please upload your resume PDF.")
    elif not job_description.strip():
        st.error("Please paste a job description.")
    else:
        try:
            text = extract_text(uploaded)
            with st.spinner("Analyzing your resume..."):
                st.session_state["result"] = analyze(text, job_description)
        except (ValueError, RuntimeError) as e:
            st.error(str(e))

if "result" in st.session_state:
    show_results(st.session_state["result"])

st.markdown('<div class="footer">Built with Python, Streamlit and Google Gemini</div>', unsafe_allow_html=True)
