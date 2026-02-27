import pytest
from django.urls import reverse
from rest_framework import status

from tests.factories import UserFactory


@pytest.mark.django_db
def test_jwt_auth_flow(api_client):
    user = UserFactory(email="test@example.com")
    url = reverse("token_obtain_pair")
    response = api_client.post(url, {"email": user.email, "password": "password123"}, format="json")
    assert response.status_code == status.HTTP_200_OK
    assert "access" in response.data
    assert "refresh" in response.data


@pytest.mark.django_db
def test_idea_generate_endpoint(api_client):
    user = UserFactory()
    api_client.force_authenticate(user=user)
    url = "/api/ideas/ideas/generate/"
    response = api_client.post(url, {"title": "Test Idea"}, format="json")
    assert response.status_code in {status.HTTP_201_CREATED, status.HTTP_400_BAD_REQUEST}

