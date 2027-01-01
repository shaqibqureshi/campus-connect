from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model


class CampusConnectTests(TestCase):

    def test_login_page(self):
        response = self.client.get(reverse("account_login"))
        self.assertEqual(response.status_code, 200)

    def test_home_unauthenticated(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "account/login.html")

    def test_home_authenticated(self):
        user = get_user_model().objects.create_user(
            username="testuser", email="test@example.com", password="testpassword123"
        )

        self.client.force_login(user)

        response = self.client.get(reverse("home"))

        self.assertRedirects(
            response, reverse("dashboard"), fetch_redirect_response=False
        )
