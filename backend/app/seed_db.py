from sqlalchemy.orm import Session
from app.models import User, Customer, Prediction, Analytics
from app.security import hash_password
from datetime import datetime
import random

def seed_database(db: Session):
    """
    Seed database with sample data for development
    """
    
    # Check if data already exists
    if db.query(User).first():
        print("Database already seeded. Skipping...")
        return
    
    # Create sample users
    users = [
        User(
            email="admin@example.com",
            username="admin",
            full_name="Admin User",
            hashed_password=hash_password("admin123"),
            is_admin=True,
            is_active=True
        ),
        User(
            email="user1@example.com",
            username="user1",
            full_name="John Doe",
            hashed_password=hash_password("user123"),
            is_admin=False,
            is_active=True
        ),
        User(
            email="user2@example.com",
            username="user2",
            full_name="Jane Smith",
            hashed_password=hash_password("user123"),
            is_admin=False,
            is_active=True
        ),
    ]
    db.add_all(users)
    db.commit()
    print(f"✓ Created {len(users)} users")
    
    # Create sample customers
    customer_templates = [
        {"name": "Alice Johnson", "email": "alice@email.com", "phone": "+1-555-0101", "tenure_months": 2, "monthly_charges": 120.0, "contract_type": "Month-to-month", "internet_service": "Fiber optic"},
        {"name": "Bob Wilson", "email": "bob@email.com", "phone": "+1-555-0102", "tenure_months": 36, "monthly_charges": 65.0, "contract_type": "Two year", "internet_service": "DSL"},
        {"name": "Carol Davis", "email": "carol@email.com", "phone": "+1-555-0103", "tenure_months": 12, "monthly_charges": 95.0, "contract_type": "One year", "internet_service": "Fiber optic"},
        {"name": "David Martinez", "email": "david@email.com", "phone": "+1-555-0104", "tenure_months": 4, "monthly_charges": 150.0, "contract_type": "Month-to-month", "internet_service": "Fiber optic"},
        {"name": "Eve Brown", "email": "eve@email.com", "phone": "+1-555-0105", "tenure_months": 24, "monthly_charges": 85.0, "contract_type": "Two year", "internet_service": "DSL"},
        {"name": "Frank Lee", "email": "frank@email.com", "phone": "+1-555-0106", "tenure_months": 1, "monthly_charges": 110.0, "contract_type": "Month-to-month", "internet_service": "Fiber optic"},
        {"name": "Grace White", "email": "grace@email.com", "phone": "+1-555-0107", "tenure_months": 48, "monthly_charges": 70.0, "contract_type": "Two year", "internet_service": "DSL"},
        {"name": "Henry Miller", "email": "henry@email.com", "phone": "+1-555-0108", "tenure_months": 6, "monthly_charges": 100.0, "contract_type": "One year", "internet_service": "Fiber optic"},
        {"name": "Iris Taylor", "email": "iris@email.com", "phone": "+1-555-0109", "tenure_months": 18, "monthly_charges": 80.0, "contract_type": "Two year", "internet_service": "Cable"},
        {"name": "Jack Anderson", "email": "jack@email.com", "phone": "+1-555-0110", "tenure_months": 3, "monthly_charges": 125.0, "contract_type": "Month-to-month", "internet_service": "Fiber optic"},
    ]
    
    customers = [
        Customer(
            customer_id=f"CUST{str(i+1).zfill(5)}",
            name=template["name"],
            email=template["email"],
            phone=template["phone"],
            tenure_months=template["tenure_months"],
            monthly_charges=template["monthly_charges"],
            total_charges=template["monthly_charges"] * template["tenure_months"],
            contract_type=template["contract_type"],
            internet_service=template["internet_service"],
            churn_risk_score=random.uniform(0.2, 0.9),
            is_churned=random.choice([True, False]) if template["tenure_months"] < 6 else False
        )
        for i, template in enumerate(customer_templates)
    ]
    db.add_all(customers)
    db.commit()
    print(f"✓ Created {len(customers)} customers")
    
    # Create sample predictions
    predictions = [
        Prediction(
            user_id=users[0].id,
            customer_id=customers[i].id,
            churn_probability=customers[i].churn_risk_score,
            prediction_class="Churn" if customers[i].churn_risk_score > 0.5 else "No Churn",
            confidence_score=random.uniform(0.75, 0.99),
            model_version="1.0.0"
        )
        for i in range(len(customers))
    ]
    db.add_all(predictions)
    db.commit()
    print(f"✓ Created {len(predictions)} predictions")
    
    print("\n✅ Database seeding completed!")
