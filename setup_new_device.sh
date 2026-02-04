#!/bin/bash

echo "========================================"
echo "   Wiki Quiz App - New Device Setup"
echo "========================================"
echo

echo "Step 1: Setting up Backend..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -c "from database import engine; from models import Base; Base.metadata.create_all(bind=engine)"
cd ..

echo
echo "Step 2: Setting up Frontend..."
cd frontend
npm install
cd ..

echo
echo "========================================"
echo "   Setup Complete!"
echo "========================================"
echo
echo "To run the application:"
echo "1. Run: ./run.sh"
echo "2. Or manually start:"
echo "   - Backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo "   - Frontend: cd frontend && npm run dev"
echo
echo "Access at: http://localhost:3000"
echo