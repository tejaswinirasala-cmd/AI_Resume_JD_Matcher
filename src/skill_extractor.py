SKILLS = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data science",
    "numpy",
    "pandas",
    "matplotlib",
    "scikit-learn",
    "tensorflow",
    "keras",
    "nlp",
    "git",
    "aws",
    "docker",
    "power bi",
    "excel"
]

def extract_skills(text):
    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))


if __name__ == "__main__":
    sample = """
    I have experience in Python, SQL, Machine Learning,
    Deep Learning, Pandas and AWS.
    """

    print(extract_skills(sample))