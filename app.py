import streamlit as st
import tempfile

from src.pdf_parser import extract_text_from_pdf
from src.preprocessing import preprocess_text
from src.skill_extractor import extract_skills
from src.similarity import calculate_similarity

st.title("AI Resume JD Matcher")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

jd = st.text_area("Enter Job Description")

if st.button("Match Resume"):

    if uploaded_file is not None and jd:

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            pdf_path = tmp.name

        resume_text = extract_text_from_pdf(pdf_path)

        clean_resume = preprocess_text(resume_text)
        clean_jd = preprocess_text(jd)

        skills = extract_skills(clean_resume)

        score = calculate_similarity(clean_resume, clean_jd)

        st.subheader("Extracted Skills")
        st.write(skills)

        st.subheader("Resume Match Score")
        st.success(f"{score}%")

    else:
        st.warning("Please upload a resume and enter a Job Description.")