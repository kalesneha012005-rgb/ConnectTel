import pytest


def test_get_analytics_overview(test_client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.get("/analytics/overview", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "total_customers" in data
    assert "churned_customers" in data
    assert "churn_rate" in data
    assert "avg_churn_risk" in data


def test_get_churn_distribution(test_client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.get("/analytics/churn-distribution", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "distribution" in data
    assert isinstance(data["distribution"], list)


def test_get_trends(test_client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.get("/analytics/trends?days=30", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "trends" in data


def test_get_insights(test_client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.get("/analytics/insights", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "insights" in data
    assert isinstance(data["insights"], list)


def test_get_model_performance(test_client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.get("/analytics/model-performance", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "accuracy" in data
    assert "precision" in data
    assert "recall" in data
