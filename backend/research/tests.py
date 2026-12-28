from datetime import timedelta

from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Search


class SearchAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="nandini",
            password="strong-password-123",
        )
        self.other_user = User.objects.create_user(
            username="otheruser",
            password="strong-password-123",
        )
        self.client.force_authenticate(user=self.user)

    def test_user_can_create_trimmed_search(self):
        response = self.client.post(
            "/api/searches/",
            {"keyword": "  artificial intelligence  "},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["keyword"], "artificial intelligence")

    def test_blank_search_is_rejected(self):
        response = self.client.post(
            "/api/searches/",
            {"keyword": "   "},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("keyword", response.data)

    def test_searches_are_paginated(self):
        for number in range(11):
            Search.objects.create(
                user=self.user,
                keyword=f"keyword {number}",
            )

        response = self.client.get("/api/searches/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 11)
        self.assertEqual(len(response.data["results"]), 10)
        self.assertIsNotNone(response.data["next"])

    def test_user_cannot_delete_another_users_search(self):
        other_search = Search.objects.create(
            user=self.other_user,
            keyword="private keyword",
        )

        response = self.client.delete(f"/api/searches/{other_search.id}/")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(Search.objects.filter(id=other_search.id).exists())


class DashboardAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="dashboarduser",
            password="strong-password-123",
        )
        self.client.force_authenticate(user=self.user)

    def test_dashboard_returns_correct_stats_and_trend(self):
        Search.objects.create(user=self.user, keyword="Artificial Intelligence")
        Search.objects.create(user=self.user, keyword="Artificial Intelligence")
        Search.objects.create(user=self.user, keyword="YouTube thumbnails")

        old_search = Search.objects.create(
            user=self.user,
            keyword="old topic",
        )
        Search.objects.filter(id=old_search.id).update(
            created_at=timezone.now() - timedelta(days=20)
        )

        response = self.client.get("/api/dashboard/stats/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["totalSearches"], 4)
        self.assertEqual(response.data["thisWeek"], 3)
        self.assertEqual(
            response.data["topKeywords"][0]["keyword"],
            "Artificial Intelligence",
        )
        self.assertEqual(response.data["topKeywords"][0]["count"], 2)
        self.assertEqual(len(response.data["searchTrend"]), 7)

        trend_total = sum(day["count"] for day in response.data["searchTrend"])
        self.assertEqual(trend_total, 3)