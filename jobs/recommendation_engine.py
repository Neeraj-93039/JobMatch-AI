from .similarity import cosine_similarity

def normalize(value):
    """Normalize text for case-insensitive comparison."""
    return str(value).strip().lower()


def calculate_skill_score(candidate_skills, required_skills):
    """Calculate the percentage of required skills the candidate has."""
    candidate_skills = {
        normalize(skill) for skill in candidate_skills
    }

    required_skills = {
        normalize(skill) for skill in required_skills
    }

    if not required_skills:
        return 0

    matched_skills = candidate_skills.intersection(required_skills)

    return (len(matched_skills) / len(required_skills)) * 100


def calculate_experience_score(candidate_experience, required_experience):
    """Give full marks when experience meets the requirement."""
    if required_experience <= 0:
        return 100

    return min(
        (candidate_experience / required_experience) * 100,
        100
    )


def calculate_location_score(preferred_location, job_location):
    """Treat Remote jobs as compatible with any location preference."""
    preferred = normalize(preferred_location)
    job = normalize(job_location)

    if job == "remote" or preferred == job:
        return 100

    return 0


def calculate_match(candidate, job):
    """Calculate the weighted candidate-job match score."""
    skill_score = calculate_skill_score(
        candidate.skills,
        job.required_skills
    )

    experience_score = calculate_experience_score(
        candidate.experience_years,
        job.experience_required
    )

    location_score = calculate_location_score(
        candidate.preferred_location,
        job.location
    )

    
    rule_based_score = (
        skill_score * 0.70
        + experience_score * 0.15
        + location_score * 0.15
    )

    semantic_score = None

    if candidate.embedding and job.embedding:
        similarity = cosine_similarity(
            candidate.embedding,
            job.embedding
        )

        # Convert cosine similarity into a 0-100 score.
        semantic_score = max(0, min(1, similarity)) * 100

        # Combine rule-based and semantic scores.
        final_score = (
            rule_based_score * 0.60
            + semantic_score * 0.40
        )
    else:
        final_score = rule_based_score


    matched_skills = [
        skill for skill in job.required_skills
        if normalize(skill) in {
            normalize(candidate_skill)
            for candidate_skill in candidate.skills
        }
    ]

    
    explanation = (
        f"Matched skills: {', '.join(matched_skills) if matched_skills else 'None'}. "
        f"Skill score: {skill_score:.1f}%. "
        f"Experience score: {experience_score:.1f}%. "
        f"Location score: {location_score:.1f}%. "
        f"Semantic score: "
        f"{semantic_score:.1f}%"
        if semantic_score is not None
        else
        f"Matched skills: {', '.join(matched_skills) if matched_skills else 'None'}. "
        f"Skill score: {skill_score:.1f}%. "
        f"Experience score: {experience_score:.1f}%. "
        f"Location score: {location_score:.1f}%. "
        f"Semantic score unavailable; using rule-based score."
    )


    return round(final_score, 2), explanation
