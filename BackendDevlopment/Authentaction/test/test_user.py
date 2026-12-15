from fastapi import status
from routers.auth import get_current_user
from models import User
from .test_main import TestingSessionLocal, client, test_user,authenticated_client

from fastapi import status

def test_return_user(test_user,authenticated_client):
    response = authenticated_client.get('/users')

    assert response.status_code == status.HTTP_200_OK

    assert response.json() == {
        "username": "raj",
        "email": "raj@gmail.com",
        "first_name": "raj",
        "last_name": "varma",
        "role": "admin"
    }

def test_change_password(test_user,authenticated_client):
    # Prepare the request payload
    payload = {
        "password": "password",
        "new_password": "new_password"
    }

    # Send the PUT request to change the password
    response = authenticated_client.put('/users/password', json=payload)

    # Assert the response status code
    assert response.status_code == status.HTTP_204_NO_CONTENT

    # Verify that the password has been changed in the database
    db = TestingSessionLocal()
    user_model = db.query(User).filter(User.id == test_user.id).first()
    assert user_model is not None
    assert user_model.hashed_password != test_user.hashed_password  # Password should be different now
    db.close()

def test_change_password_incorrect_current_password(test_user,authenticated_client):
    # Prepare the request payload with an incorrect current password
    payload = {
        "password": "wrong_password",
        "new_password": "new_password"
    }

    # Send the PUT request to change the password
    response = authenticated_client.put('/users/password', json=payload)

    # Assert the response status code and error message
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail": "Error Matching Password"}

    # Verify that the password has not been changed in the database
    db = TestingSessionLocal()
    user_model = db.query(User).filter(User.id == test_user.id).first()
    assert user_model is not None
    assert user_model.hashed_password == test_user.hashed_password  # Password should be the same
    db.close()

