import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from main import app

# Use SQLite for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(scope="session")
def db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_client():
    return client


@pytest.fixture
def test_user_data():
    return {
        "email": "test@example.com",
        "username": "testuser",
        "full_name": "Test User",
        "password": "password123"
    }


@pytest.fixture
def test_customer_data():
    return {
        "customer_id": "CUST001",
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "+1-234-567-8900",
        "tenure_months": 24,
        "monthly_charges": 75.5,
        "total_charges": 1812.0,
        "contract_type": "Two year",
        "internet_service": "Fiber optic"
    }


@pytest.fixture
def registered_user(test_client, test_user_data):
    response = test_client.post("/auth/register", json=test_user_data)
    return response.json()


@pytest.fixture
def auth_token(test_client, registered_user, test_user_data):
    response = test_client.post(
        "/auth/login",
        json={"email": test_user_data["email"], "password": test_user_data["password"]}
    )
    return response.json()["access_token"]
