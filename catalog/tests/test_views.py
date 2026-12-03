from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class CatalogViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testreader', password='password123')

    def test_index_view_status_code(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)

    def test_redirect_if_not_logged_in_for_my_borrowed(self):
        response = self.client.get(reverse('my-borrowed'))
        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_can_access_my_borrowed(self):
        self.client.login(username='testreader', password='password123')
        response = self.client.get(reverse('my-borrowed'))
        self.assertEqual(response.status_code, 200)
