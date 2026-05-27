from typing import List, Optional
from datetime import datetime
from sqlalchemy import and_, or_
from sqlalchemy.orm import Session
from app.models import Customer, Prediction

class CustomerService:
    """
    Business logic service for customer operations
    """
    
    @staticmethod
    def get_high_risk_customers(db: Session, threshold: float = 0.7) -> List[Customer]:
        """Get customers with high churn risk"""
        return db.query(Customer).filter(Customer.churn_risk_score >= threshold).all()
    
    @staticmethod
    def get_at_risk_customers(db: Session) -> List[Customer]:
        """Get customers at any risk of churning"""
        return db.query(Customer).filter(Customer.churn_risk_score > 0.4).all()
    
    @staticmethod
    def get_customers_by_tenure(db: Session, min_months: int, max_months: int) -> List[Customer]:
        """Get customers by tenure range"""
        return db.query(Customer).filter(
            and_(
                Customer.tenure_months >= min_months,
                Customer.tenure_months <= max_months
            )
        ).all()
    
    @staticmethod
    def get_customers_by_contract(db: Session, contract_type: str) -> List[Customer]:
        """Get customers by contract type"""
        return db.query(Customer).filter(Customer.contract_type == contract_type).all()
    
    @staticmethod
    def get_churned_customers(db: Session) -> List[Customer]:
        """Get customers who have churned"""
        return db.query(Customer).filter(Customer.is_churned == True).all()
    
    @staticmethod
    def update_churn_risk(db: Session, customer_id: int, risk_score: float) -> Optional[Customer]:
        """Update customer churn risk score"""
        customer = db.query(Customer).filter(Customer.id == customer_id).first()
        if customer:
            customer.churn_risk_score = risk_score
            customer.last_prediction_date = datetime.utcnow()
            db.commit()
            db.refresh(customer)
        return customer

class PredictionService:
    """
    Business logic service for prediction operations
    """
    
    @staticmethod
    def get_user_predictions(db: Session, user_id: int, limit: int = 50) -> List[Prediction]:
        """Get predictions made by a specific user"""
        return db.query(Prediction).filter(Prediction.user_id == user_id).limit(limit).all()
    
    @staticmethod
    def get_customer_predictions(db: Session, customer_id: int) -> List[Prediction]:
        """Get all predictions for a customer"""
        return db.query(Prediction).filter(Prediction.customer_id == customer_id).all()
    
    @staticmethod
    def get_latest_prediction(db: Session, customer_id: int) -> Optional[Prediction]:
        """Get the latest prediction for a customer"""
        return db.query(Prediction).filter(
            Prediction.customer_id == customer_id
        ).order_by(Prediction.created_at.desc()).first()
    
    @staticmethod
    def get_predictions_by_model_version(db: Session, version: str) -> List[Prediction]:
        """Get predictions from a specific model version"""
        return db.query(Prediction).filter(Prediction.model_version == version).all()
