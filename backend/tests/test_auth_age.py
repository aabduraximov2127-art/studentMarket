import pytest
from datetime import date, timedelta
from django.urls import reverse
from rest_framework.test import APIClient

from apps.accounts.models import User


@pytest.fixture
def api():
    return APIClient()


@pytest.fixture
def adult_birth():
    return date.today() - timedelta(days=365 * 18)


@pytest.mark.django_db
def test_register_rejects_underage(api):
    underage = date.today() - timedelta(days=365 * 15)
    resp = api.post(
        "/api/v1/auth/register/",
        {
            "username": "kid16",
            "email": "kid@example.com",
            "first_name": "Kid",
            "last_name": "User",
            "birth_date": underage.isoformat(),
            "password": "StrongPass123!",
            "password_confirm": "StrongPass123!",
            "accept_terms": True,
        },
        format="json",
    )
    assert resp.status_code == 400


@pytest.mark.django_db
def test_register_rejects_future_birth(api):
    future = date.today() + timedelta(days=10)
    resp = api.post(
        "/api/v1/auth/register/",
        {
            "username": "future",
            "email": "future@example.com",
            "first_name": "F",
            "last_name": "U",
            "birth_date": future.isoformat(),
            "password": "StrongPass123!",
            "password_confirm": "StrongPass123!",
            "accept_terms": True,
        },
        format="json",
    )
    assert resp.status_code == 400


@pytest.mark.django_db
def test_register_creates_pending_user(api, adult_birth):
    resp = api.post(
        "/api/v1/auth/register/",
        {
            "username": "azizbek",
            "email": "aziz@example.com",
            "first_name": "Azizbek",
            "last_name": "A",
            "birth_date": adult_birth.isoformat(),
            "password": "StrongPass123!",
            "password_confirm": "StrongPass123!",
            "accept_terms": True,
        },
        format="json",
    )
    assert resp.status_code == 201
    assert resp.data["status"] == "pending"
    user = User.objects.get(username="azizbek")
    assert user.is_active is False
    assert user.role == User.Role.CLIENT
