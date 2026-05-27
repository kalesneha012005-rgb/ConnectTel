#!/bin/bash

# ConnectTel Backend Setup Script

set -e

echo "🚀 ConnectTel Backend Setup"
echo "==========================="

# Check Python version
echo "\n📦 Checking Python version..."
PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✓ Python $PYTHON_VERSION installed"

# Create virtual environment
echo "\n🔧 Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "\n⚡ Activating virtual environment..."
source venv/bin/activate || . venv/Scripts/activate
echo "✓ Virtual environment activated"

# Install dependencies
echo "\n📥 Installing dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"

# Create .env file
echo "\n⚙️  Setting up environment..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✓ Created .env file (please update with your settings)"
else
    echo "✓ .env file already exists"
fi

# Initialize database
echo "\n🗄️  Initializing database..."
python -m app.init_db
echo "✓ Database initialized"

# Run migrations
echo "\n🔄 Running migrations..."
alembic upgrade head
echo "✓ Migrations completed"

# Seed database
echo "\n🌱 Seeding database..."
python -c "from app.database import SessionLocal; from app.seed_db import seed_database; db = SessionLocal(); seed_database(db); db.close()"
echo "✓ Database seeded"

echo "\n✅ Setup completed!"
echo "\n📝 Next steps:"
echo "   1. Update .env with your PostgreSQL credentials"
echo "   2. Run 'make dev' to start the development server"
echo "   3. Visit http://localhost:8000/docs for API documentation"
