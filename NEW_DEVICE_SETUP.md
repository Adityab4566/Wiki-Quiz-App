# 💻 New Device Setup Guide

Complete step-by-step instructions to run Wiki Quiz App on a new laptop/device.

## 📋 Prerequisites Installation

### 1. Install Python 3.8+
**Windows:**
```bash
# Download from https://www.python.org/downloads/
# During installation, check "Add Python to PATH"
python --version  # Verify installation
```

**macOS:**
```bash
# Install using Homebrew
brew install python
python3 --version  # Verify installation
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version  # Verify installation
```

### 2. Install Node.js 16+
**Windows/macOS:**
```bash
# Download from https://nodejs.org/
node --version  # Verify installation
npm --version   # Verify npm installation
```

**Linux (Ubuntu/Debian):**
```bash
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
node --version  # Verify installation
```

### 3. Install PostgreSQL 12+
**Windows:**
```bash
# Download from https://www.postgresql.org/download/windows/
# During installation, remember the password for 'postgres' user
```

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### 4. Create Database
```bash
# Connect to PostgreSQL (use your postgres password)
psql -U postgres

# Create database (in PostgreSQL prompt)
CREATE DATABASE wiki_quiz;
\q
```

## 🚀 Project Setup Commands

### Step 1: Get the Project
```bash
# Copy the project folder to your new device
# Or clone from repository if available
cd path/to/wiki-quiz-app
```

### Step 2: Backend Setup
```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install Python dependencies
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic requests beautifulsoup4 python-dotenv python-multipart langchain langchain-google-genai google-generativeai

# Create database tables
python -c "from database import engine; from models import Base; Base.metadata.create_all(bind=engine)"
```

### Step 3: Frontend Setup
```bash
# Navigate to frontend (new terminal)
cd frontend

# Install Node.js dependencies
npm install
```

### Step 4: Configure Environment Variables
Edit `backend/.env` file with your credentials:
```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/wiki_quiz
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

**Get Google AI API Key:**
1. Go to https://aistudio.google.com/app/apikey
2. Create new API key
3. Copy and paste in .env file

### Step 5: Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux
uvicorn main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Step 6: Access Application
- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 🧪 Test Installation
```bash
# Test the API (new terminal)
python test_app.py
```

## 🔧 Troubleshooting

### Database Connection Issues
```bash
# Check PostgreSQL is running
# Windows: Check Services for PostgreSQL
# macOS: brew services list | grep postgresql
# Linux: sudo systemctl status postgresql

# Test database connection
psql -U postgres -d wiki_quiz -c "SELECT 1;"
```

### Python Module Issues
```bash
# Ensure virtual environment is activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Reinstall dependencies if needed
pip install --upgrade pip
pip install -r requirements.txt
```

### Port Conflicts
```bash
# Check if ports are in use
# Windows: netstat -an | findstr :8000
# macOS/Linux: lsof -i :8000

# Kill processes if needed
# Windows: taskkill /F /PID <process_id>
# macOS/Linux: kill -9 <process_id>
```

### Node.js Issues
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json  # macOS/Linux
# rmdir /s node_modules & del package-lock.json  # Windows
npm install
```

## 📦 Complete Dependencies List

**Backend Python packages:**
- fastapi
- uvicorn
- sqlalchemy
- psycopg2-binary
- pydantic
- requests
- beautifulsoup4
- python-dotenv
- python-multipart
- langchain
- langchain-google-genai
- google-generativeai

**Frontend Node.js packages:**
- react
- react-dom
- vite
- tailwindcss
- axios
- lucide-react

## 🎯 Quick Start Script

**Windows (run.bat):**
```batch
@echo off
echo Starting Wiki Quiz App...
start "Backend" cmd /k "cd backend && venv\Scripts\activate && uvicorn main:app --reload"
timeout /t 3 /nobreak >nul
start "Frontend" cmd /k "cd frontend && npm run dev"
echo App starting... Open http://localhost:3000
```

**macOS/Linux (run.sh):**
```bash
#!/bin/bash
echo "Starting Wiki Quiz App..."
cd backend && source venv/bin/activate && uvicorn main:app --reload &
sleep 3
cd ../frontend && npm run dev &
echo "App starting... Open http://localhost:3000"
```

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed  
- [ ] PostgreSQL running
- [ ] Database 'wiki_quiz' created
- [ ] Virtual environment activated
- [ ] All Python packages installed
- [ ] All Node.js packages installed
- [ ] Environment variables configured
- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Can generate quiz from Wikipedia URL

---

**🎉 Your Wiki Quiz App is ready to use on the new device!**