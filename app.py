import streamlit as st
from pypdf import PdfReader

from matcher import match

st.title("Resume–Job Matcher")

upload = st.file_uploader("Your resume (PDF or TXT)", type=["pdf", "txt"])
job = st.text_area("Job description", height=220)

if st.button("Check my match", type="primary"):
    if not upload or not job.strip():
        st.warning("Add your resume and paste a job description.")
        st.stop()
    if upload.name.lower().endswith(".pdf"):
        resume = "\n".join(p.extract_text() or "" for p in PdfReader(upload).pages)
    else:
        resume = upload.getvalue().decode("utf-8", errors="ignore")
    if not resume.strip():
        st.error("No text found. Scanned PDFs won't work.")
        st.stop()

    result = match(resume, job)
    st.metric("Match score", f"{result['score']}%")
    st.subheader("Skills you show")
    st.write(", ".join(result["matched"]) or "None found")
    st.subheader("Skills to add")
    st.write(", ".join(result["missing"]) or "None missing from our list")