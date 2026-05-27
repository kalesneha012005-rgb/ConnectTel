# ConnectTel Backend - Complete Setup Guide

## 🚀 Quick Start

### Local Development

```bash
# 1. Clone and enter backend directory
cd connecttel/backend

# 2. Run setup script
bash setup.sh

# 3. Update .env with your PostgreSQL credentials
DATABASE_URL=postgresql://user:password@localhost:5432/connecttel

# 4. Start development server
make dev
```

API will be available at: **http://localhost:8000**

### Docker Setup

```bash
# 1. Build and start containers
make docker-up

# 2. Check logs
make logs

# 3. API will be at http://localhost:8000

# 4. Stop containers
make docker-down
```

## 📚 API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 🧪 Testing

```bash
# Run all tests
make test

# Run tests with coverage report
make test-coverage

# Run specific test file
pytest tests/test_auth.py -v

# Run with markers
pytest -m "not slow"
```

## 🗄️ Database

### Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "Description"

# Apply migrations
make db-migrate

# Rollback last migration
alembic downgrade -1

# View migration status
alembic current
```

### Seeding

```bash
# Seed database with sample data
make db-seed
```

## 📁 Project Structure

```
backend/
├── main.py                  # Application entry point
├── requirements.txt         # Dependencies
├── Dockerfile              # Container image
├── docker-compose.yml      # Multi-container setup
├── Makefile               # Common commands
├── setup.sh               # Setup script
├── entrypoint.sh          # Docker entrypoint
├── pytest.ini             # Test configuration
├── alembic.ini            # Migration configuration
├── alembic/
│   ├── env.py            # Migration environment
│   └── versions/          # Migration scripts
├── app/
│   ├── __init__.py
│   ├── config.py          # Settings
│   ├── database.py        # Database connection
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic schemas
│   ├── security.py        # JWT authentication
│   ├── exceptions.py      # Error handling
│   ├── logging_config.py  # Logging setup
│   ├── rate_limiter.py    # Rate limiting
│   ├── cache.py           # Caching layer
│   ├── ml_models.py       # ML prediction logic
│   ├── services.py        # Business logic
│   ├── init_db.py         # Database initialization
│   ├── seed_db.py         # Sample data
│   └── routers/           # API endpoints
│       ├── auth.py
│       ├── customers.py
│       ├── predictions.py
│       ├── analytics.py
│       ├── users.py
│       └── admin.py
├── tests/                 # Test suite
│   ├── conftest.py
│   ├── test_security.py
│   ├── test_auth.py
│   ├── test_customers.py
│   ├── test_analytics.py
│   └── test_main.py
└── logs/                  # Application logs
```

## 🔧 Available Commands

```bash
make help           # Show all available commands
make install        # Install dependencies
make dev            # Run development server
make test           # Run all tests
make test-coverage  # Run tests with coverage
make db-seed        # Seed database
make db-migrate     # Run migrations
make docker-build   # Build Docker image
make docker-up      # Start containers
make docker-down    # Stop containers
make logs           # View container logs
make clean          # Clean cache and temp files
```

## 🔐 Environment Variables

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/connecttel

# JWT
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# Application
APP_ENV=development
DEBUG=True
```

## 📊 Features

### Authentication
- ✅ User registration and login
- ✅ JWT token-based authentication
- ✅ Password hashing with bcrypt
- ✅ Role-based access control (Admin/User)

### Customers
- ✅ CRUD operations
- ✅ Bulk import
- ✅ Churn risk scoring
- ✅ Customer filtering and search

### Predictions
- ✅ Single customer predictions
- ✅ Batch predictions
- ✅ CSV file upload
- ✅ SHAP explainability
- ✅ Prediction history

### Analytics
- ✅ Dashboard overview
- ✅ Churn distribution
- ✅ Trend analysis
- ✅ Business insights
- ✅ Model performance metrics

### Admin Panel
- ✅ User management
- ✅ System statistics
- ✅ Role management
- ✅ User deactivation

### Infrastructure
- ✅ PostgreSQL database
- ✅ Alembic migrations
- ✅ Docker containerization
- ✅ Comprehensive logging
- ✅ Error handling
- ✅ Rate limiting
- ✅ Response caching
- ✅ CORS support
- ✅ GZIP compression

## 🐛 Troubleshooting

### Database Connection Error
```bash
# Ensure PostgreSQL is running and DATABASE_URL is correct
psql $DATABASE_URL
```

### Port Already in Use
```bash
# Use a different port
uvicorn main:app --port 8001
```

### Migration Issues
```bash
# Reset migrations (development only)
alembic downgrade base
alembic upgrade head
```

### Docker Issues
```bash
# Rebuild without cache
docker-compose build --no-cache

# Remove all containers
docker-compose down -v
```

## 📝 License

MIT License
