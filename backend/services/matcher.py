from sklearn.metrics.pairwise import cosine_similarity
from backend.models.embedding_model import get_embedding


def match_resume_jd(resume_data, jd_data):

    scores = {}
    total = 0
    count = 0

    for section in resume_data:
        r_text = resume_data.get(section, "")
        j_text = jd_data.get(section, "")

        if r_text and j_text:
            emb1 = get_embedding(r_text)
            emb2 = get_embedding(j_text)

            sim = cosine_similarity([emb1], [emb2])[0][0]

            scores[section] = round(sim * 100, 2)
            total += sim
            count += 1

    # 🔥 FIX: handle empty / weak resume
    if count == 0:
        return 10, {"note": "Resume content too weak or not parsed"}

    final_score = round((total / count) * 100, 2)

    return final_score, scores