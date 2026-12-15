from fastapi import status
from models import Todo
from routers.auth import bcrypt_context, get_current_user, get_db
from .test_main import TestingSessionLocal, client, test_user

import pytest

@pytest.fixture
def token(test_user):
    payload = {
        "username": test_user.username,
        "password": "password"
    }

    response = client.post(
        "/auth/login",
        data=payload
    )

    assert response.status_code == status.HTTP_200_OK

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"

    return data["access_token"]


def test_create_user():
    payload = {
        "username": "testuser",
        "email": "testuser@gmail.com",
        "first_name": "Test",
        "last_name": "User",
        "password": "password123",
        "role": "user"
    }

    response = client.post(
        "/auth/register",
        json=payload
    )

    assert response.status_code == status.HTTP_201_CREATED

    data = response.json()

    assert data["username"] == payload["username"]
    assert data["email"] == payload["email"]

    assert "hashed_password" not in data

def test_create_access_token(test_user):
    payload = {
        "username": test_user.username,
        "password": "password"
    }

    response = client.post(
        "/auth/login",
        data=payload
    )

    assert response.status_code == status.HTTP_200_OK

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"
    # return data["access_token"]

def test_create_access_token_invalid_credentials():
    payload = {
        "username": "invaliduser",
        "password": "wrongpassword"
    }

    response = client.post(
        "/auth/login",
        data=payload
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail": "Invalid username or password"}

def test_get_current_user_valid_token(token):

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        "/auth/me",
        headers=headers
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["username"] == "raj"

def test_get_current_user_invalid_token():
    headers = {
        "Authorization": f"Bearer invalid_token"
    }

    response = client.get(
        "/auth/me",
        headers=headers
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
