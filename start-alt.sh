#!/bin/bash

# BM25 Search Service Alternative Startup Script (using requirements.txt)

echo "Starting BM25 Search Service (Alternative method)..."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies from requirements.txt
echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

# Check if Docker Compose is available
if command -v docker-compose &> /dev/null; then
    echo "Starting services with Docker Compose..."
    docker-compose up -d
    
    # Wait for services to be ready
    echo "Waiting for services to be ready..."
    sleep 15
    
    # Run database migrations
    echo "Running database migrations..."
    alembic upgrade head
elif command -v docker &> /dev/null; then
    echo "Docker Compose not found, but Docker is available."
    echo "Please install Docker Compose or start PostgreSQL and OpenSearch manually."
    echo "You can also run: docker compose up -d (newer Docker versions)"
else
    echo "Docker not found. Please install Docker and Docker Compose."
    echo "Or start PostgreSQL and OpenSearch manually."
fi

# Start the FastAPI server
echo "Starting FastAPI server..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 || uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
