#!/bin/bash

# BM25 Search Frontend Startup Script

echo "🚀 Starting BM25 Search Frontend..."

# Check if we're in the frontend directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: Please run this script from the frontend directory"
    echo "Usage: cd frontend && ./start.sh"
    exit 1
fi

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    exit 1
fi

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ Error: pip3 is not installed"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📥 Installing requirements..."
pip install -r requirements.txt

# Check if Streamlit is installed
if ! python -c "import streamlit" 2>/dev/null; then
    echo "❌ Error: Streamlit installation failed"
    exit 1
fi

echo "✅ Frontend dependencies installed successfully!"

# Check if backend is running
echo "🔍 Checking if backend is running..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Backend is running on http://localhost:8000"
else
    echo "⚠️ Warning: Backend is not running on http://localhost:8000"
    echo "Please start the backend first with: docker compose up -d"
    echo "Continuing anyway..."
fi

# Start Streamlit
echo "🌐 Starting Streamlit frontend..."
echo "Frontend will be available at: http://localhost:8501"
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py --server.port 8501 --server.address 0.0.0.0
