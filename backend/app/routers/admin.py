from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import User, Customer, Analytics
from app.schemas import User as UserSchema
from app.security import get_current_user

router = APIRouter()

async def verify_admin(current_user: User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin access required")
    return current_user

@router.get("/users", response_model=List[UserSchema])
async def list_users(db: Session = Depends(get_db), admin_user: User = Depends(verify_admin)):
    users = db.query(User).all()
    return users

@router.get("/stats")
async def get_admin_stats(db: Session = Depends(get_db), admin_user: User = Depends(verify_admin)):
    total_users = db.query(User).count()
    total_customers = db.query(Customer).count()
    total_predictions = db.query(Analytics).count()
    
    return {
        "total_users": total_users,
        "total_customers": total_customers,
        "total_predictions": total_predictions,
        "active_users": db.query(User).filter(User.is_active == True).count()
    }

@router.put("/users/{user_id}/admin")
async def toggle_admin(user_id: int, db: Session = Depends(get_db), admin_user: User = Depends(verify_admin)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    user.is_admin = not user.is_admin
    db.commit()
    db.refresh(user)
    
    return {"message": f"User admin status updated to {user.is_admin}"}

@router.put("/users/{user_id}/deactivate")
async def deactivate_user(user_id: int, db: Session = Depends(get_db), admin_user: User = Depends(verify_admin)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    user.is_active = False
    db.commit()
    
    return {"message": "User deactivated successfully"}
