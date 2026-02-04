# 🚀 Installation Guide

## Quick Setup Commands

### 1. Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic requests beautifulsoup4 python-dotenv python-multipart langchain langchain-google-genai google-generativeai
python -c "from database import engine; from models import Base; Base.metadata.create_all(bind=engine)"
```

### 2. Frontend Setup
```bash
cd frontend
npm install
```

### 3. Run Application

**Option A: Use Run Scripts**
- Windows: Double-click `run.bat`
- macOS/Linux: `./run.sh`

**Option B: Manual Start**

Terminal 1 (Backend):
```bash
cd backend
venv\Scripts\activate  # Windows
uvicorn main:app --reload
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

### 4. Access App
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

## Prerequisites
- Python 3.8+
- Node.js 16+
- PostgreSQL (running with database `wiki_quiz`)
- Internet connection for AI API calls

## Credentials
Already configured in `backend/.env`:
- Database: `postgresql://postgres:Adityab%4066@localhost:5432/wiki_quiz`
- Google AI API Key: `AIzaSyA5U2nAa_I0Wf1dKP5sPVLKqvqT9S5jnKI`

## Troubleshooting
- **Database Error**: Ensure PostgreSQL is running and `wiki_quiz` database exists
- **Module Errors**: Activate virtual environment and reinstall dependencies
- **Port Conflicts**: Ensure ports 3000 and 8000 are available