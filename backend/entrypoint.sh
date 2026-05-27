#!/bin/bash

# Docker entrypoint script

set -e

echo "Starting ConnectTel Backend..."

# Run migrations
echo "Running database migrations..."
alembic upgrade head

# Seed database if needed
echo "Checking database..."
python -c "from app.database import SessionLocal; from app.seed_db import seed_database; db = SessionLocal(); seed_database(db); db.close()" || true

# Start the application
echo "Starting Uvicorn..."
exec uvicorn main:app --host 0.0.0.0 --port 8000 --reload
