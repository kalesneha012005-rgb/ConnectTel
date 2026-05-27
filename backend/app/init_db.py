import os
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.seed_db import seed_database

def init_db():
    """
    Initialize database with tables and seed data
    """
    print("🔄 Initializing database...")
    
    # Create tables
    print("📋 Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created")
    
    # Seed data
    print("🌱 Seeding database...")
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
