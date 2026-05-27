from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime

# ===== User Schemas =====
class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    password: Optional[str] = None

class User(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ===== Auth Schemas =====
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class LoginRequest(BaseModel):
    email: str
    password: str

# ===== Customer Schemas =====
class CustomerBase(BaseModel):
    customer_id: str
    name: str
    email: str
    phone: str
    tenure_months: int
    monthly_charges: float
    total_charges: float
    contract_type: str
    internet_service: str

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    churn_risk_score: float
    is_churned: bool
    last_prediction_date: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class CustomerBulkCreate(BaseModel):
    customers: List[CustomerCreate]

# ===== Prediction Schemas =====
class PredictionBase(BaseModel):
    churn_probability: float
    prediction_class: str
    confidence_score: float
    shap_values: Optional[Dict[str, Any]] = None
    model_version: str

class PredictionCreate(BaseModel):
    customer_id: int

class Prediction(PredictionBase):
    id: int
    user_id: int
    customer_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class PredictionBatchRequest(BaseModel):
    customer_ids: List[int]

class PredictionBatchResponse(BaseModel):
    total: int
    succeeded: int
    failed: int
    predictions: List[Prediction]

# ===== Analytics Schemas =====
class AnalyticsData(BaseModel):
    total_customers: int
    total_churned: int
    churn_rate: float
    avg_churn_risk: float
    high_risk_count: int
    medium_risk_count: int
    low_risk_count: int
    model_accuracy: float
    date: datetime
    
    class Config:
        from_attributes = True

class ChartData(BaseModel):
    label: str
    value: float

class TrendData(BaseModel):
    date: str
    churn_rate: float
    avg_risk: float

# ===== Report Schemas =====
class ReportBase(BaseModel):
    title: str
    description: str
    report_type: str

class ReportCreate(ReportBase):
    data: Dict[str, Any]

class Report(ReportBase):
    id: int
    user_id: int
    file_url: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# ===== Insight Schemas =====
class Insight(BaseModel):
    title: str
    description: str
    recommendation: str
    impact: str  # High, Medium, Low
    priority: int  # 1-5

class InsightList(BaseModel):
    insights: List[Insight]
