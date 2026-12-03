
from django.test import TestCase

from .similarity import cosine_similarity

from .recommendation_engine import (
    calculate_skill_score,
    calculate_experience_score,
    calculate_location_score,
)


class RecommendationEngineTests(TestCase):

    def test_full_skill_match(self):
        score = calculate_skill_score(
            ["Python", "Django", "SQL"],
            ["Python", "Django", "SQL"]
        )
        self.assertEqual(score, 100)

    def test_partial_skill_match(self):
        score = calculate_skill_score(
            ["Python", "Django"],
            ["Python", "Django", "SQL", "React"]
        )
        self.assertEqual(score, 50)

    def test_skill_matching_is_case_insensitive(self):
        score = calculate_skill_score(
            ["python", "DJANGO"],
            ["Python", "Django"]
        )
        self.assertEqual(score, 100)

    def test_empty_required_skills(self):
        score = calculate_skill_score(
            ["Python"],
            []
        )
        self.assertEqual(score, 0)

    def test_experience_requirement_met(self):
        score = calculate_experience_score(2, 2)
        self.assertEqual(score, 100)

    def test_experience_requirement_partially_met(self):
        score = calculate_experience_score(1, 2)
        self.assertEqual(score, 50)

    def test_remote_job_matches_any_location(self):
        score = calculate_location_score("Jabalpur", "Remote")
        self.assertEqual(score, 100)

    def test_identical_vectors(self):
        score = cosine_similarity([1, 0, 0], [1, 0, 0])
        self.assertAlmostEqual(score, 1.0)

    def test_orthogonal_vectors(self):
        score = cosine_similarity([1, 0], [0, 1])
        self.assertAlmostEqual(score, 0.0)

    def test_opposite_vectors(self):
        score = cosine_similarity([1, 0], [-1, 0])
        self.assertAlmostEqual(score, -1.0)

    def test_mismatched_dimensions(self):
        with self.assertRaises(ValueError):
            cosine_similarity([1, 2], [1, 2, 3])
