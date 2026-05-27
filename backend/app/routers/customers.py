from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import User, Customer
from app.schemas import Customer as CustomerSchema, CustomerCreate, CustomerBulkCreate
from app.security import get_current_user

router = APIRouter()

@router.get("/", response_model=List[CustomerSchema])
async def get_customers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    customers = db.query(Customer).offset(skip).limit(limit).all()
    return customers

@router.get("/{customer_id}", response_model=CustomerSchema)
async def get_customer(customer_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return customer

@router.post("/", response_model=CustomerSchema)
async def create_customer(customer: CustomerCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_customer = Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

@router.post("/bulk", response_model=dict)
async def bulk_create_customers(bulk_data: CustomerBulkCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    created_count = 0
    skipped_count = 0
    
    for customer_data in bulk_data.customers:
        existing = db.query(Customer).filter(Customer.customer_id == customer_data.customer_id).first()
        if existing:
            skipped_count += 1
            continue
        
        db_customer = Customer(**customer_data.dict())
        db.add(db_customer)
        created_count += 1
    
    db.commit()
    return {"created": created_count, "skipped": skipped_count, "total": len(bulk_data.customers)}

@router.put("/{customer_id}", response_model=CustomerSchema)
async def update_customer(customer_id: int, customer_update: CustomerCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not db_customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    
    for key, value in customer_update.dict().items():
        setattr(db_customer, key, value)
    
    db.commit()
    db.refresh(db_customer)
    return db_customer

@router.delete("/{customer_id}")
async def delete_customer(customer_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not db_customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    
    db.delete(db_customer)
    db.commit()
    return {"message": "Customer deleted successfully"}
