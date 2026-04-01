#!/bin/bash

# FLUX Image Agent - Run Script

echo "🚀 Starting FLUX Image Agent..."

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo "📝 Creating from .env.example..."
    cp .env.example .env
    echo "✅ Please edit .env with your API keys before running again"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -e . --quiet

# Run the server
echo "✨ Starting server on port 8088..."
echo "📚 API Documentation: http://localhost:8088/docs"
echo ""
python -m app.main
