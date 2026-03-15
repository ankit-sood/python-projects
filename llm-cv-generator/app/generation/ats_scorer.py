from app.models.ats_model import ATSScore


def calculate_ats_score(resume, job):
    job_keywords = set([k.lower() for k in job.keywords])
    resume_skills = set([s.lower() for s in resume.skills])

    matched = job_keywords.intersection(resume_skills)

    missing = job_keywords.difference(resume_skills)

    if len(job_keywords) == 0:
        score = 0
    else:
        score = int((len(matched) / len(job_keywords)) * 100)

    suggestions = []

    for skill in missing:
        suggestions.append(f"Consider adding experience with {skill}")

    return ATSScore(
        score=score,
        matched_keywords=list(matched),
        missing_keywords=list(missing),
        suggestions=suggestions
    )