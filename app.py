import os

import streamlit as st

st.set_page_config(page_title="📄 Resume & Job Match Agent", layout="wide")

# Load configuration before importing modules that use OpenAI.
try:
    configured_api_key = st.secrets.get("OPENAI_API_KEY")
except Exception:
    configured_api_key = None
configured_api_key = configured_api_key or os.getenv("OPENAI_API_KEY")
if configured_api_key:
    os.environ["OPENAI_API_KEY"] = configured_api_key

from resume_parser import parse_resume
from job_fetcher import fetch_jobs
from job_matcher import match_jobs
from keyword_enhancer import suggest_keywords


def similarity_color(sim):
    if sim > 0.8:
        return "🟢"
    if sim > 0.5:
        return "🟡"
    return "🔴"


with st.sidebar:
    st.header("💡 Tips")
    st.write("""
    - Upload your updated resume (PDF) for best matches
    - Use specific job titles (e.g., AI Engineer, Data Scientist)
    - Location 'Remote' returns broader results
    - Similarity is a text comparison, not a hiring probability
    """)

st.title("📄 Resume & Job Match Agent")
st.info("Demo mode: the current job fetcher uses a small hard-coded sample dataset, not live job listings. Similarity scores are text comparisons, not hiring probabilities or ATS scores.")

resume = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])
if resume:
    with st.spinner("Parsing Resume..."):
        resume_text = parse_resume(resume)
    st.subheader("📝 Parsed Resume Text")
    st.write(resume_text[:500] + ("..." if len(resume_text) > 500 else ""))

    job_query = st.text_input("Enter Job Role (e.g., AI Engineer)", value="AI Engineer")
    location = st.text_input("Enter Job Location (e.g., Remote)", value="Remote")
    if job_query:
        jobs = fetch_jobs(job_query, location, limit=20)
        matched_jobs = match_jobs(resume_text, jobs)
        if matched_jobs:
            st.subheader(f"🔎 Top {len(matched_jobs)} Job Matches for Your Resume")
            for job in matched_jobs:
                sim = job["similarity"]
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"### {job['title']} at {job['company_name']} {similarity_color(sim)}")
                    st.markdown(f"📍 {job['candidate_required_location']}")
                    st.write(job["description"][:300] + "...")
                with col2:
                    st.markdown(f"**Text similarity:** {sim * 100:.1f}%")
                    st.markdown(f"[Apply Here]({job.get('url', '#')})")
                st.markdown("---")

            if configured_api_key:
                with st.spinner("Generating keyword suggestions..."):
                    try:
                        keywords = suggest_keywords(resume_text, matched_jobs)
                        st.subheader("📌 Suggested Keywords to Enhance Your Resume")
                        st.markdown(keywords)
                    except Exception as exc:
                        st.warning(f"Keyword suggestions are unavailable: {exc}")
            else:
                st.info("Add OPENAI_API_KEY to Streamlit secrets or the environment to enable keyword suggestions.")
        else:
            st.warning("No matching demo listings were found for this query.")
else:
    st.info("Please upload a resume to get started.")
