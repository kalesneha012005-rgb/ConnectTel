import pytest


def test_register_user(test_client, test_user_data):
    response = test_client.post("/auth/register", json=test_user_data)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == test_user_data["email"]
    assert data["username"] == test_user_data["username"]
    assert "id" in data


def test_register_duplicate_email(test_client, test_user_data, registered_user):
    response = test_client.post("/auth/register", json=test_user_data)
    assert response.status_code == 409


def test_login_success(test_client, registered_user, test_user_data):
    response = test_client.post(
        "/auth/login",
        json={"email": test_user_data["email"], "password": test_user_data["password"]}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_invalid_password(test_client, registered_user, test_user_data):
    response = test_client.post(
        "/auth/login",
        json={"email": test_user_data["email"], "password": "wrong_password"}
    )
    assert response.status_code == 401


def test_login_invalid_email(test_client):
    response = test_client.post(
        "/auth/login",
        json={"email": "nonexistent@example.com", "password": "password123"}
    )
    assert response.status_code == 401


def test_get_current_user(test_client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.get("/auth/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "email" in data


def test_get_current_user_invalid_token(test_client):
    headers = {"Authorization": "Bearer invalid_token"}
    response = test_client.get("/auth/me", headers=headers)
    assert response.status_code == 403
