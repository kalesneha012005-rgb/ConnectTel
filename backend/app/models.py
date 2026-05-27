from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    username = Column(String, unique=True, index=True)
    full_name = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    predictions = relationship("Prediction", back_populates="user")
    reports = relationship("Report", back_populates="user")

class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String, unique=True, index=True)
    name = Column(String)
    email = Column(String)
    phone = Column(String)
    tenure_months = Column(Integer)
    monthly_charges = Column(Float)
    total_charges = Column(Float)
    contract_type = Column(String)
    internet_service = Column(String)
    churn_risk_score = Column(Float, default=0.0)
    is_churned = Column(Boolean, default=False)
    last_prediction_date = Column(DateTime)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    predictions = relationship("Prediction", back_populates="customer")

class Prediction(Base):
    __tablename__ = "predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    customer_id = Column(Integer, ForeignKey("customers.id"))
    churn_probability = Column(Float)
    prediction_class = Column(String)  # "Churn" or "No Churn"
    confidence_score = Column(Float)
    shap_values = Column(JSON)  # Store SHAP explanation
    model_version = Column(String)
    created_at = Column(DateTime, server_default=func.now())
    
    user = relationship("User", back_populates="predictions")
    customer = relationship("Customer", back_populates="predictions")

class Analytics(Base):
    __tablename__ = "analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, server_default=func.now())
    total_customers = Column(Integer)
    total_churned = Column(Integer)
    churn_rate = Column(Float)
    avg_churn_risk = Column(Float)
    high_risk_count = Column(Integer)  # churn_risk > 0.7
    medium_risk_count = Column(Integer)  # 0.4 < churn_risk <= 0.7
    low_risk_count = Column(Integer)  # churn_risk <= 0.4
    model_accuracy = Column(Float)
    created_at = Column(DateTime, server_default=func.now())

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    description = Column(Text)
    report_type = Column(String)  # "churn_analysis", "customer_insights", etc.
    data = Column(JSON)
    file_url = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    
    user = relationship("User", back_populates="reports")
