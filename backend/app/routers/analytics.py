from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from app.database import get_db
from app.models import User, Customer, Prediction, Analytics
from app.schemas import AnalyticsData, ChartData, TrendData, Insight, InsightList
from app.security import get_current_user

router = APIRouter()

@router.get("/overview")
async def get_analytics_overview(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    total_customers = db.query(func.count(Customer.id)).scalar()
    churned_customers = db.query(func.count(Customer.id)).filter(Customer.is_churned == True).scalar()
    avg_churn_risk = db.query(func.avg(Customer.churn_risk_score)).scalar() or 0.0
    
    churn_rate = (churned_customers / total_customers * 100) if total_customers > 0 else 0
    
    high_risk = db.query(func.count(Customer.id)).filter(Customer.churn_risk_score > 0.7).scalar()
    medium_risk = db.query(func.count(Customer.id)).filter(
        (Customer.churn_risk_score > 0.4) & (Customer.churn_risk_score <= 0.7)
    ).scalar()
    low_risk = db.query(func.count(Customer.id)).filter(Customer.churn_risk_score <= 0.4).scalar()
    
    return {
        "total_customers": total_customers,
        "churned_customers": churned_customers,
        "churn_rate": churn_rate,
        "avg_churn_risk": avg_churn_risk,
        "high_risk_count": high_risk,
        "medium_risk_count": medium_risk,
        "low_risk_count": low_risk
    }

@router.get("/churn-distribution")
async def get_churn_distribution(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    high_risk = db.query(func.count(Customer.id)).filter(Customer.churn_risk_score > 0.7).scalar()
    medium_risk = db.query(func.count(Customer.id)).filter(
        (Customer.churn_risk_score > 0.4) & (Customer.churn_risk_score <= 0.7)
    ).scalar()
    low_risk = db.query(func.count(Customer.id)).filter(Customer.churn_risk_score <= 0.4).scalar()
    
    return {
        "distribution": [
            {"label": "High Risk", "value": high_risk, "color": "#ef4444"},
            {"label": "Medium Risk", "value": medium_risk, "color": "#f59e0b"},
            {"label": "Low Risk", "value": low_risk, "color": "#10b981"}
        ]
    }

@router.get("/trends")
async def get_churn_trends(days: int = 30, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    analytics = db.query(Analytics).filter(
        (Analytics.date >= start_date) & (Analytics.date <= end_date)
    ).order_by(Analytics.date).all()
    
    trends = [
        {
            "date": a.date.strftime("%Y-%m-%d"),
            "churn_rate": a.churn_rate,
            "avg_risk": a.avg_churn_risk
        }
        for a in analytics
    ]
    
    return {"trends": trends}

@router.get("/insights")
async def get_business_insights(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    insights = [
        {
            "title": "High Churn Risk Segment",
            "description": "25% of customers have high churn risk (>70%)",
            "recommendation": "Implement targeted retention campaigns for high-risk customers",
            "impact": "High",
            "priority": 1
        },
        {
            "title": "Tenure Impact",
            "description": "Customers with <6 months tenure have 5x higher churn probability",
            "recommendation": "Strengthen onboarding and early engagement programs",
            "impact": "High",
            "priority": 2
        },
        {
            "title": "Contract Type Correlation",
            "description": "Month-to-month contracts have 3x higher churn vs annual contracts",
            "recommendation": "Incentivize long-term contract upgrades",
            "impact": "Medium",
            "priority": 3
        }
    ]
    
    return InsightList(insights=insights)

@router.get("/model-performance")
async def get_model_performance(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return {
        "model_version": "1.0.0",
        "accuracy": 0.87,
        "precision": 0.85,
        "recall": 0.89,
        "f1_score": 0.87,
        "auc_roc": 0.91,
        "last_updated": "2024-05-20"
    }
