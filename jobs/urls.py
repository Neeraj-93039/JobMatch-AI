
from django.urls import path
from .views import (
    CandidateListCreateAPIView,
    JobListCreateAPIView,
    RecommendationListAPIView,
    GenerateRecommendationsAPIView,
    GenerateEmbeddingsAPIView,
)

urlpatterns = [
    path(
        "candidates/",
        CandidateListCreateAPIView.as_view(),
        name="candidate-list-create"
    ),

    path(
        "jobs/",
        JobListCreateAPIView.as_view(),
        name="job-list-create"
    ),

    path(
        "recommendations/<int:candidate_id>/",
        RecommendationListAPIView.as_view(),
        name="candidate-recommendations"
    ),
    path(
        "recommendations/generate/<int:candidate_id>/",
        GenerateRecommendationsAPIView.as_view(),
        name="generate-recommendations"
    ),
    path(
        "embeddings/generate/<int:candidate_id>/",
        GenerateEmbeddingsAPIView.as_view(),
        name="generate-embeddings"
    ),
]
