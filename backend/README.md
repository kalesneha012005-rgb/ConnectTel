# ConnectTel Backend API

FastAPI-based backend for the ConnectTel customer churn prediction platform.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- PostgreSQL 12+
- pip

### Installation

1. Clone the repository
```bash
cd connecttel/backend
```

2. Create virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Setup environment variables
```bash
cp .env.example .env
```

Edit `.env` with your database credentials:
```
DATABASE_URL=postgresql://user:password@localhost:5432/connecttel
```

5. Run the server
```bash
python main.py
```

API will be available at: http://localhost:8000

## 📚 API Documentation

### Interactive Docs
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Endpoints

#### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `GET /auth/me` - Get current user

#### Customers
- `GET /customers/` - List all customers
- `GET /customers/{id}` - Get customer details
- `POST /customers/` - Create customer
- `POST /customers/bulk` - Bulk import customers
- `PUT /customers/{id}` - Update customer
- `DELETE /customers/{id}` - Delete customer

#### Predictions
- `POST /predictions/single/{customer_id}` - Predict single customer
- `POST /predictions/batch` - Batch predictions
- `POST /predictions/upload` - Upload CSV for predictions
- `GET /predictions/history` - Get prediction history

#### Analytics
- `GET /analytics/overview` - Get overview stats
- `GET /analytics/churn-distribution` - Get churn distribution
- `GET /analytics/trends` - Get trends over time
- `GET /analytics/insights` - Get business insights
- `GET /analytics/model-performance` - Get model metrics

#### Admin
- `GET /admin/users` - List all users (admin only)
- `GET /admin/stats` - Get system stats (admin only)
- `PUT /admin/users/{id}/admin` - Toggle admin role
- `PUT /admin/users/{id}/deactivate` - Deactivate user

#### Users
- `GET /users/profile` - Get user profile
- `PUT /users/profile` - Update profile
- `DELETE /users/account` - Delete account

## 🏗️ Project Structure

```
backend/
├── main.py                # Application entry point
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
└── app/
    ├── config.py         # Settings
    ├── database.py       # Database setup
    ├── models.py         # SQLAlchemy models
    ├── schemas.py        # Pydantic schemas
    ├── security.py       # Auth & security
    ├── ml_models.py      # ML prediction logic
    └── routers/          # API endpoints
        ├── auth.py       # Authentication
        ├── customers.py  # Customer management
        ├── predictions.py # Churn predictions
        ├── analytics.py  # Analytics endpoints
        ├── users.py      # User management
        └── admin.py      # Admin endpoints
```

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication:

1. User registers/logs in and receives JWT token
2. Include token in `Authorization` header for protected endpoints
3. Token expires based on `ACCESS_TOKEN_EXPIRE_MINUTES` setting

```bash
curl -H "Authorization: Bearer <token>" http://localhost:8000/api/customers
```

## 💾 Database Models

### User
- User accounts and authentication
- Admin role management

### Customer
- Telecom customer data
- Churn risk scores
- Service subscriptions

### Prediction
- ML prediction results
- SHAP explainability values
- Model versioning

### Analytics
- Aggregated metrics and KPIs
- Historical trends
- Model performance

### Report
- Generated reports
- Report metadata and data

## 🤖 ML Model Integration

The `ml_models.py` module contains prediction logic. Currently uses heuristic scoring.

To integrate a trained model:
1. Save the model to `models/` directory
2. Load model in `predict_churn()` function
3. Use real feature vectors instead of heuristics

## 📊 Sample Request/Response

### Login
```bash
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}

Response:
{
  "access_token": "eyJhbGci...",
  "token_type": "bearer"
}
```

### Create Customer
```bash
POST /customers/
Authorization: Bearer <token>
Content-Type: application/json

{
  "customer_id": "CUST001",
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+1-234-567-8900",
  "tenure_months": 24,
  "monthly_charges": 75.5,
  "total_charges": 1812.0,
  "contract_type": "Two year",
  "internet_service": "Fiber optic"
}
```

## 🐛 Troubleshooting

### Database Connection Error
```
Alchemy Error: could not translate host name
```
Check DATABASE_URL in .env and ensure PostgreSQL is running.

### Port Already in Use
```bash
# Use different port
python main.py --port 8001
```

### Missing Dependencies
```bash
pip install -r requirements.txt --upgrade
```

## 📝 License

MIT License
