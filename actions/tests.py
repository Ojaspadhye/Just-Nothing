from django.test import TestCase
from rest_framework.test import APIRequestFactory, APITestCase
from rest_framework import status
from django.urls import reverse
from actions.models import actions

# Create your tests here.

class ActionViewSetTest(APITestCase):

    def test_base_actions(self):
        url = reverse("action-make-actions")

        data = {
            "todo": "test task",
        }

        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def complete_actions(self):
        url = reverse("action-make-actions")

        data = {
            "todo": "test task",
            "discription": "test discription",
            "is_periodic": False
        }

        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
