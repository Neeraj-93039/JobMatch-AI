
from django.db import models


class Candidate(models.Model):

    full_name = models.CharField(max_length=150)

    email = models.EmailField(unique=True)

    # Store skills as a JSON list, e.g. ["Python", "Django", "SQL"]
    skills = models.JSONField(default=list)

    experience_years = models.FloatField(default=0)

    preferred_role = models.CharField(max_length=150)

    preferred_location = models.CharField(max_length=150)

    embedding = models.JSONField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class Job(models.Model):

    title = models.CharField(max_length=200)

    company = models.CharField(max_length=150)

    description = models.TextField()

    # Store required skills as a JSON list
    required_skills = models.JSONField(default=list)

    experience_required = models.FloatField(default=0)

    location = models.CharField(max_length=150)

    job_type = models.CharField(max_length=50, default="Full-time")

    embedding = models.JSONField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} at {self.company}"


class Recommendation(models.Model):

    candidate = models.ForeignKey(
        Candidate,
        on_delete=models.CASCADE,
        related_name="recommendations"
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="recommendations"
    )

    match_score = models.FloatField(default=0)

    explanation = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("candidate", "job")
        ordering = ["-match_score"]

    def __str__(self):
        return f"{self.candidate.full_name} - {self.job.title}"
