import pytest


def test_create_customer(test_client, auth_token, test_customer_data):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.post("/customers/", json=test_customer_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["customer_id"] == test_customer_data["customer_id"]
    assert data["name"] == test_customer_data["name"]


def test_get_customers(test_client, auth_token, test_customer_data):
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Create a customer first
    test_client.post("/customers/", json=test_customer_data, headers=headers)
    
    # Get all customers
    response = test_client.get("/customers/", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_customer(test_client, auth_token, test_customer_data):
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Create a customer first
    create_response = test_client.post("/customers/", json=test_customer_data, headers=headers)
    customer_id = create_response.json()["id"]
    
    # Get specific customer
    response = test_client.get(f"/customers/{customer_id}", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["customer_id"] == test_customer_data["customer_id"]


def test_get_nonexistent_customer(test_client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = test_client.get("/customers/999", headers=headers)
    assert response.status_code == 404


def test_update_customer(test_client, auth_token, test_customer_data):
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Create a customer first
    create_response = test_client.post("/customers/", json=test_customer_data, headers=headers)
    customer_id = create_response.json()["id"]
    
    # Update customer
    update_data = test_customer_data.copy()
    update_data["name"] = "Jane Doe"
    
    response = test_client.put(f"/customers/{customer_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Jane Doe"


def test_delete_customer(test_client, auth_token, test_customer_data):
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Create a customer first
    create_response = test_client.post("/customers/", json=test_customer_data, headers=headers)
    customer_id = create_response.json()["id"]
    
    # Delete customer
    response = test_client.delete(f"/customers/{customer_id}", headers=headers)
    assert response.status_code == 200
    
    # Verify deletion
    get_response = test_client.get(f"/customers/{customer_id}", headers=headers)
    assert get_response.status_code == 404
