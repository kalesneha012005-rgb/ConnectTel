import pytest
from app.security import hash_password, verify_password, create_access_token


def test_hash_password():
    password = "test_password_123"
    hashed = hash_password(password)
    assert hashed != password
    assert verify_password(password, hashed)


def test_verify_wrong_password():
    password = "test_password_123"
    wrong_password = "wrong_password"
    hashed = hash_password(password)
    assert not verify_password(wrong_password, hashed)


def test_create_access_token():
    data = {"sub": "1"}
    token = create_access_token(data)
    assert token is not None
    assert isinstance(token, str)
    assert len(token) > 0
