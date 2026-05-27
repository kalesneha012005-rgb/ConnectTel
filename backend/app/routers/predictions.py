from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import pandas as pd
import numpy as np
from io import StringIO
from app.database import get_db
from app.models import User, Customer, Prediction
from app.schemas import Prediction as PredictionSchema, PredictionBatchRequest, PredictionBatchResponse
from app.security import get_current_user
from app.ml_models import predict_churn

router = APIRouter()

@router.post("/single/{customer_id}", response_model=PredictionSchema)
async def predict_single_customer(customer_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    
    # Make prediction
    prediction_result = predict_churn(customer)
    
    prediction = Prediction(
        user_id=current_user.id,
        customer_id=customer.id,
        churn_probability=prediction_result["probability"],
        prediction_class=prediction_result["class"],
        confidence_score=prediction_result["confidence"],
        shap_values=prediction_result.get("shap"),
        model_version="1.0.0"
    )
    
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    
    return prediction

@router.post("/batch", response_model=PredictionBatchResponse)
async def predict_batch(batch_request: PredictionBatchRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    customers = db.query(Customer).filter(Customer.id.in_(batch_request.customer_ids)).all()
    
    if not customers:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No customers found")
    
    predictions = []
    for customer in customers:
        prediction_result = predict_churn(customer)
        prediction = Prediction(
            user_id=current_user.id,
            customer_id=customer.id,
            churn_probability=prediction_result["probability"],
            prediction_class=prediction_result["class"],
            confidence_score=prediction_result["confidence"],
            shap_values=prediction_result.get("shap"),
            model_version="1.0.0"
        )
        predictions.append(prediction)
    
    db.add_all(predictions)
    db.commit()
    
    for pred in predictions:
        db.refresh(pred)
    
    return PredictionBatchResponse(
        total=len(batch_request.customer_ids),
        succeeded=len(predictions),
        failed=len(batch_request.customer_ids) - len(predictions),
        predictions=predictions
    )

@router.post("/upload")
async def upload_predictions(file: UploadFile = File(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        contents = await file.read()
        df = pd.read_csv(StringIO(contents.decode('utf-8')))
        
        # Validate CSV structure
        required_columns = ['customer_id', 'tenure_months', 'monthly_charges']
        if not all(col in df.columns for col in required_columns):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid CSV structure")
        
        predictions = []
        for _, row in df.iterrows():
            # Find or create customer
            customer = db.query(Customer).filter(Customer.customer_id == row['customer_id']).first()
            if not customer:
                continue
            
            prediction_result = predict_churn(customer)
            prediction = Prediction(
                user_id=current_user.id,
                customer_id=customer.id,
                churn_probability=prediction_result["probability"],
                prediction_class=prediction_result["class"],
                confidence_score=prediction_result["confidence"],
                shap_values=prediction_result.get("shap"),
                model_version="1.0.0"
            )
            predictions.append(prediction)
        
        db.add_all(predictions)
        db.commit()
        
        return {"message": "File processed successfully", "predictions_count": len(predictions)}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/history", response_model=List[PredictionSchema])
async def get_prediction_history(skip: int = 0, limit: int = 50, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    predictions = db.query(Prediction).filter(Prediction.user_id == current_user.id).offset(skip).limit(limit).all()
    return predictions
