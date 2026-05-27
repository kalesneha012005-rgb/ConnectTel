# Makefile for common backend tasks

.PHONY: help install dev test db-seed db-migrate clean docker-build docker-up docker-down logs

help:
	@echo "ConnectTel Backend - Available Commands"
	@echo "======================================="
	@echo "make install          - Install dependencies"
	@echo "make dev              - Run development server"
	@echo "make test             - Run tests"
	@echo "make test-coverage    - Run tests with coverage"
	@echo "make lint             - Run linting"
	@echo "make db-seed          - Seed database with sample data"
	@echo "make db-migrate       - Run database migrations"
	@echo "make docker-build     - Build Docker image"
	@echo "make docker-up        - Start Docker containers"
	@echo "make docker-down      - Stop Docker containers"
	@echo "make clean            - Clean up cache and temp files"

install:
	pip install -r requirements.txt

dev:
	uvicorn main:app --reload --port 8000

test:
	pytest tests/ -v

test-coverage:
	pytest tests/ --cov=app --cov-report=html

db-seed:
	python -c "from app.database import SessionLocal; from app.seed_db import seed_database; db = SessionLocal(); seed_database(db); db.close()"

db-migrate:
	alembic upgrade head

docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

logs:
	docker-compose logs -f backend

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf dist build *.egg-info
