#!/bin/bash

# Quick start script for the web interface

echo "🚀 Starting RAG Hallucination Tester..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run ./setup.sh first"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found. Please run ./setup.sh first"
    exit 1
fi

# Start Flask backend
echo "🔧 Starting Flask backend on http://localhost:5000"
echo ""
echo "📱 Open index.html in your browser to use the web interface"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
