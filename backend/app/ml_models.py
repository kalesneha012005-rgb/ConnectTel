from app.models import Customer

def _clip_value(value: float, min_value: float = 0.0, max_value: float = 1.0) -> float:
    return max(min(value, max_value), min_value)


def predict_churn(customer: Customer) -> dict:
    """
    Placeholder ML prediction function.
    In production, this would load a trained model and use it for predictions.
    """
    
    # Normalize input features
    tenure_score = min(customer.tenure_months / 24, 1.0)  # Normalize to 0-1
    charges_score = min(customer.monthly_charges / 150, 1.0)  # Normalize to 0-1
    
    # Simple heuristic for demo (replace with real ML model)
    base_score = 0.5
    
    # Short tenure increases churn risk
    if customer.tenure_months < 6:
        base_score += 0.25
    elif customer.tenure_months < 12:
        base_score += 0.15
    
    # High charges increase churn risk
    if customer.monthly_charges > 100:
        base_score += 0.15
    
    # Month-to-month contracts increase risk
    if customer.contract_type == "Month-to-month":
        base_score += 0.20
    elif customer.contract_type == "One year":
        base_score -= 0.10
    elif customer.contract_type == "Two year":
        base_score -= 0.15
    
    # Fiber optic internet increases churn
    if customer.internet_service == "Fiber optic":
        base_score += 0.10
    
    # Clamp score between 0 and 1
    churn_probability = _clip_value(base_score, 0.0, 1.0)
    
    # Classification
    prediction_class = "Churn" if churn_probability >= 0.5 else "No Churn"
    confidence_score = max(churn_probability, 1 - churn_probability)
    
    # Mock SHAP values
    shap_values = {
        "tenure_months": -0.15 if customer.tenure_months > 12 else 0.20,
        "monthly_charges": 0.10 if customer.monthly_charges > 100 else -0.05,
        "contract_type": 0.20 if customer.contract_type == "Month-to-month" else -0.10,
        "internet_service": 0.10 if customer.internet_service == "Fiber optic" else 0.0
    }
    
    return {
        "probability": float(churn_probability),
        "class": prediction_class,
        "confidence": float(confidence_score),
        "shap": shap_values
    }
