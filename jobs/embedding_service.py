
import os

from google import genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=API_KEY)


def generate_embedding(text):
    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=text
    )

    return response.embeddings[0].values


if __name__ == "__main__":
    sample_text = (
        "Python backend developer experienced in "
        "Django, REST APIs, SQL and backend development."
    )

    vector = generate_embedding(sample_text)

    print("Embedding generated successfully!")
    print("Vector dimensions:", len(vector))
    print("First five values:", vector[:5])


def build_candidate_text(candidate):
    return f"""
    Candidate profile:
    Skills: {", ".join(candidate.skills)}
    Preferred role: {candidate.preferred_role}
    Experience: {candidate.experience_years} years
    Preferred location: {candidate.preferred_location}
    """


def build_job_text(job):
    return f"""
    Job title: {job.title}
    Company: {job.company}
    Description: {job.description}
    Required skills: {", ".join(job.required_skills)}
    Experience required: {job.experience_required} years
    Location: {job.location}
    """
