# JobMatch AI

An AI-powered job recommendation system built with Django REST Framework and Google Gemini embeddings.

## Features

- Candidate profile management through REST APIs
- Job listing management through REST APIs
- Rule-based job matching using skills, experience, and location
- Semantic matching using Gemini embeddings
- Cosine similarity for comparing candidate and job representations
- Weighted recommendation scoring
- Persistent recommendation storage
- Automated tests for recommendation scoring and similarity calculations

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- Google Gemini API
- Google Gen AI SDK
- Python dotenv

## Recommendation Architecture

The system combines two approaches:

1. Rule-based matching: evaluates skill overlap, experience, and location.
2. Semantic matching: compares candidate and job embeddings using cosine similarity.

The current prototype combines these scores using a configurable weighted formula.

## Current Status

Working prototype with candidate and job APIs, persisted recommendations, Gemini embedding generation, semantic similarity, and initial automated tests.

## Future Improvements

- Semantic job search
- PostgreSQL and pgvector
- Improved ranking and retrieval
- LLM-generated recommendation explanations
- Recommendation evaluation metrics
- Docker and cloud deployment

## Running Locally

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Configure `GEMINI_API_KEY` in your local `.env` file before using embedding functionality.

## API Endpoints

- `POST /api/candidates/`
- `POST /api/jobs/`
- `GET /api/recommendations/<candidate_id>/`
- `POST /api/recommendations/generate/<candidate_id>/`
- `POST /api/embeddings/generate/<candidate_id>/`
