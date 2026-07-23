import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

def preprocess_text(text):
    """
    Clean and preprocess text
    """
    doc = nlp(text.lower())

    tokens = []

    for token in doc:
        if not token.is_stop and not token.is_punct and not token.is_space:
            tokens.append(token.lemma_)

    return " ".join(tokens)
if __name__ == "__main__":
    sample_text = "I am an AI and Data Science student with Python, Machine Learning, SQL and Deep Learning skills."

    result = preprocess_text(sample_text)

    print(result)