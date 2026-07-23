from src.pdf_parser import extract_text_from_pdf
from src.preprocessing import preprocess_text
from src.skill_extractor import extract_skills
from src.similarity import calculate_similarity

# Resume PDF Path
resume_path = r"C:\Users\tejas\OneDrive\New folder\teja btech\Teja_ds_resume.pdf"

# Job Description
jd = """
Looking for a Python Developer with knowledge of
Python, SQL, Machine Learning, Deep Learning,
AWS, Git and Data Science.
"""

# Extract Resume Text
resume_text = extract_text_from_pdf(resume_path)

# Preprocess
clean_resume = preprocess_text(resume_text)
clean_jd = preprocess_text(jd)

# Extract Skills
skills = extract_skills(clean_resume)

# Similarity Score
score = calculate_similarity(clean_resume, clean_jd)

print("Extracted Skills:")
print(skills)

print("\nResume Match Score:")
print(score, "%")