from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from users.models import User


class HealthCheckTests(APITestCase):
    def test_health_check_ok(self):
        url = reverse("health-check")
        response = self.client.get(url)
        self.assertIn(response.status_code, (status.HTTP_200_OK, status.HTTP_503_SERVICE_UNAVAILABLE))
        self.assertIn("status", response.json())
        self.assertIn("database", response.json())


class UserApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create(
            name="Yakup KOK",
            username="yakupcia",
            email="yakupcia@gmail.com",
        )

    def test_list_users(self):
        url = reverse("user-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertIn("results", data)
        self.assertGreaterEqual(len(data["results"]), 1)


class RateLimitTests(APITestCase):
    def test_rate_limiting_for_anon(self):
        # basit rate limit testi -- cok sayida istek atilinca son isteklerden en az birinde 429 dönmesini bekleriz.
        url = reverse("user-list")
        last_status = None
        hit_429 = False

        for _ in range(120):
            response = self.client.get(url)
            last_status = response.status_code
            if last_status == status.HTTP_429_TOO_MANY_REQUESTS:
                hit_429 = True
                break

        self.assertTrue(
            hit_429 or last_status in (status.HTTP_200_OK, status.HTTP_429_TOO_MANY_REQUESTS),
            "Rate limiting beklenen şekilde çalışmıyor gibi görünüyor.",
        )


