#!/bin/bash
echo "============================================"
echo " Speech-to-Text Medical System - Setup"
echo "============================================"
echo ""

echo "[1/4] Setting up backend virtual environment..."
cd backend
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate

echo "[2/4] Installing backend dependencies..."
pip install -r requirements.txt
cd ..

echo "[3/4] Installing frontend dependencies..."
cd frontend/S2T-frontend
npm install
cd ../..

echo "[4/4] Checking for .env file..."
if [ ! -f "backend/.env" ]; then
    echo "WARNING: backend/.env not found."
    echo "Copy backend/.env.example to backend/.env and fill in your API keys."
fi

echo ""
echo "============================================"
echo " Setup complete."
echo ""
echo " To start the backend:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   uvicorn app.main:app --reload"
echo ""
echo " To start the frontend:"
echo "   cd frontend/S2T-frontend"
echo "   npm run dev"
echo "============================================"
