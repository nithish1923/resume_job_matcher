from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def match_jobs(resume_text, jobs):
    """Rank jobs by deterministic TF-IDF similarity to the resume text.

    The score is a text-similarity measure, not a probability of getting hired
    or an ATS score.
    """
    if not jobs:
        return []

    resume = (resume_text or "").strip()
    job_documents = [
        " ".join(
            str(job.get(field, "") or "")
            for field in ("title", "description")
        ).strip()
        for job in jobs
    ]

    if not resume:
        scores = [0.0] * len(jobs)
    else:
        vectorizer = TfidfVectorizer(stop_words="english")
        try:
            matrix = vectorizer.fit_transform([resume] + job_documents)
            scores = cosine_similarity(matrix[0:1], matrix[1:]).ravel()
        except ValueError:
            # Empty or token-free text should produce zero similarity rather
            # than failing the complete Streamlit request.
            scores = [0.0] * len(jobs)

    ranked_jobs = []
    for job, score in zip(jobs, scores):
        result = dict(job)
        result["similarity"] = float(score)
        ranked_jobs.append(result)

    return sorted(
        ranked_jobs,
        key=lambda item: item["similarity"],
        reverse=True,
    )
