
from rest_framework import serializers
from .models import Candidate, Job, Recommendation



class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = [
            "id",
            "full_name",
            "email",
            "skills",
            "experience_years",
            "preferred_role",
            "preferred_location",
            "created_at",
        ]


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = [
            "id",
            "title",
            "company",
            "description",
            "required_skills",
            "experience_required",
            "location",
            "job_type",
            "created_at",
        ]


class RecommendationSerializer(serializers.ModelSerializer):

    job = JobSerializer(read_only=True)

    class Meta:
        model = Recommendation
        fields = "__all__"
