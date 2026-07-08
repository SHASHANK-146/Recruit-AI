from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load model once when the application starts
model = SentenceTransformer("all-MiniLM-L6-v2")

def calculate_ats_score(resume_text: str, job_description: str):
    resume_embedding = model.encode([resume_text])
    jd_embedding = model.encode([job_description])

    similarity = cosine_similarity(
        resume_embedding,
        jd_embedding
    )[0][0]

    return round(similarity * 100, 2)