
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Candidate, Job, Recommendation
from .recommendation_engine import calculate_match
from rest_framework import generics
from .models import Candidate, Job, Recommendation
from .serializers import (
    CandidateSerializer,
    JobSerializer,
    RecommendationSerializer
)
from .embedding_service import (
    generate_embedding,
    build_candidate_text,
    build_job_text,
)


class CandidateListCreateAPIView(generics.ListCreateAPIView):

    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer


class JobListCreateAPIView(generics.ListCreateAPIView):

    queryset = Job.objects.all()
    serializer_class = JobSerializer


class RecommendationListAPIView(generics.ListAPIView):

    serializer_class = RecommendationSerializer

    def get_queryset(self):
        candidate_id = self.kwargs["candidate_id"]

        return Recommendation.objects.filter(
            candidate_id=candidate_id
        ).select_related("candidate", "job")


class GenerateRecommendationsAPIView(APIView):

    def post(self, request, candidate_id):
        try:
            candidate = Candidate.objects.get(id=candidate_id)
        except Candidate.DoesNotExist:
            return Response(
                {"error": "Candidate not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        jobs = Job.objects.all()
        results = []

        for job in jobs:
            score, explanation = calculate_match(candidate, job)

            recommendation, created = Recommendation.objects.update_or_create(
                candidate=candidate,
                job=job,
                defaults={
                    "match_score": score,
                    "explanation": explanation
                }
            )

            results.append({
                "job_id": job.id,
                "title": job.title,
                "company": job.company,
                "match_score": score,
                "explanation": explanation
            })

        results.sort(
            key=lambda item: item["match_score"],
            reverse=True
        )

        return Response({
            "candidate": candidate.full_name,
            "total_jobs_analyzed": len(results),
            "recommendations": results
        })


class GenerateEmbeddingsAPIView(APIView):

    def post(self, request, candidate_id):

        try:
            candidate = Candidate.objects.get(id=candidate_id)
        except Candidate.DoesNotExist:
            return Response(
                {"error": "Candidate not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            # Generate candidate embedding
            candidate_text = build_candidate_text(candidate)
            candidate.embedding = generate_embedding(candidate_text)
            candidate.save(update_fields=["embedding"])

            # Generate embeddings for all jobs
            jobs = Job.objects.all()
            processed_jobs = 0

            for job in jobs:
                job_text = build_job_text(job)
                job.embedding = generate_embedding(job_text)
                job.save(update_fields=["embedding"])
                processed_jobs += 1

            return Response({
                "message": "Embeddings generated successfully",
                "candidate": candidate.full_name,
                "jobs_processed": processed_jobs,
                "embedding_dimensions": len(candidate.embedding)
            })

        except Exception as error:
            return Response(
                {"error": str(error)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
