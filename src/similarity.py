from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_similarity(resume_text, jd_text):
    embeddings = model.encode([resume_text, jd_text])

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return round(similarity * 100, 2)


if __name__ == "__main__":
    resume = "Python SQL Machine Learning Deep Learning Pandas"
    jd = "Looking for a Python developer with SQL and Machine Learning skills"

    print(calculate_similarity(resume, jd), "%")