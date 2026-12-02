
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the pre-trained AI model only when needed
_model = None


def get_model():
    global _model

    if _model is None:
        print("Loading AI semantic model...")
        _model = SentenceTransformer("all-MiniLM-L6-v2")
        print("AI model loaded successfully!")

    return _model


def calculate_semantic_similarity(
    resume_text: str,
    job_description: str
) -> float:

    model = get_model()

    # Convert resume and job description into numerical embeddings
    embeddings = model.encode([
        resume_text,
        job_description
    ])

    # Compare the meaning of both embeddings
    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    # Convert similarity into a percentage-style score
    score = max(0, min(100, float(similarity) * 100))

    return round(score, 2)
