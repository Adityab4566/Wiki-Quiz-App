# 🧠 Wiki Quiz App

A full-stack AI-powered application that generates intelligent quizzes from Wikipedia articles using Google's Gemini AI.

![Project Status](https://img.shields.io/badge/Status-Working-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Node.js](https://img.shields.io/badge/Node.js-16+-green)
![React](https://img.shields.io/badge/React-18-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-teal)

## ✨ Features

- 🌐 **Wikipedia Scraping**: Extract content from any Wikipedia article using BeautifulSoup
- 🤖 **AI Quiz Generation**: Create intelligent multiple-choice questions using Google Gemini AI
- 💾 **PostgreSQL Storage**: Store all quizzes with full history and retrieval
- 🎨 **Modern React UI**: Beautiful, responsive interface with two main tabs
- 📊 **Quiz Modes**: Study mode (answers visible) and Quiz mode (interactive testing)
- 🔍 **Smart Validation**: Handles various answer formats and validates quiz structure
- 📈 **Progress Tracking**: Score tracking and question difficulty levels

## 🛠 Tech Stack

**Backend:**
- FastAPI (Python) - High-performance API framework
- PostgreSQL + SQLAlchemy - Database and ORM
- Google Gemini AI via LangChain - AI quiz generation
- BeautifulSoup4 - Web scraping
- Pydantic - Data validation

**Frontend:**
- React 18 with Vite - Modern frontend framework
- Tailwind CSS - Utility-first styling
- Axios - HTTP client
- Lucide React - Beautiful icons

## 🚀 Quick Start

### For Current Device (Already Set Up)
```bash
# Option 1: Use run scripts
# Windows: Double-click run.bat
# macOS/Linux: ./run.sh

# Option 2: Manual start
# Terminal 1 - Backend:
cd backend
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux
uvicorn main:app --reload

# Terminal 2 - Frontend:
cd frontend
npm run dev
```

### For New Device Setup
See **[NEW_DEVICE_SETUP.md](NEW_DEVICE_SETUP.md)** for complete installation guide.

**Quick Setup:**
```bash
# Windows: Double-click setup_new_device.bat
# macOS/Linux: ./setup_new_device.sh
```

## 🎯 How to Use

### Generate a Quiz
1. Go to the **"Generate Quiz"** tab
2. Enter any Wikipedia URL (e.g., `https://en.wikipedia.org/wiki/Artificial_intelligence`)
3. Click **"Generate Quiz"**
4. View AI-generated questions with explanations and related topics

### View Quiz History
1. Go to the **"Past Quizzes"** tab
2. Browse all previously generated quizzes
3. Click **"View Details"** to see full quiz content
4. Switch between **Study Mode** and **Quiz Mode**

### Quiz Modes
- **Study Mode**: View questions with answers and explanations visible
- **Quiz Mode**: Take the quiz interactively with scoring and progress tracking

## 📁 Project Structure

```
wiki-quiz-app/
├── backend/                 # FastAPI backend
│   ├── main.py             # Main application entry point
│   ├── models.py           # Database models (SQLAlchemy)
│   ├── schemas.py          # Pydantic schemas for validation
│   ├── database.py         # Database configuration
│   ├── scraper.py          # Wikipedia scraping logic
│   ├── llm_service.py      # AI quiz generation service
│   ├── prompt_templates.py # LangChain prompt templates
│   ├── requirements.txt    # Python dependencies
│   └── .env               # Environment variables
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   │   ├── GenerateQuiz.jsx    # Quiz generation tab
│   │   │   ├── PastQuizzes.jsx     # Quiz history tab
│   │   │   ├── QuizDisplay.jsx     # Quiz display component
│   │   │   └── LoadingSpinner.jsx  # Loading component
│   │   ├── services/       # API services
│   │   │   └── api.js      # Axios API client
│   │   ├── App.jsx         # Main app component
│   │   ├── main.jsx        # React entry point
│   │   └── index.css       # Tailwind CSS styles
│   ├── package.json        # Node.js dependencies
│   └── vite.config.js      # Vite configuration
├── sample_data/            # Test data and examples
│   ├── test_urls.txt       # Sample Wikipedia URLs
│   ├── expected_output_format.json # API response format
│   └── README.md           # Sample data documentation
├── test_app.py            # API testing script
└── README.md              # This file
```

## 🧪 Testing

Test the API endpoints:
```bash
python test_app.py
```

## 📊 Sample URLs to Try

- **Science**: https://en.wikipedia.org/wiki/Artificial_intelligence
- **Space**: https://en.wikipedia.org/wiki/Solar_System  
- **History**: https://en.wikipedia.org/wiki/World_War_II
- **Biography**: https://en.wikipedia.org/wiki/Leonardo_da_Vinci
- **Nature**: https://en.wikipedia.org/wiki/Amazon_rainforest

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check and API info |
| POST | `/generate-quiz` | Generate quiz from Wikipedia URL |
| GET | `/quizzes` | Get all quiz history |
| GET | `/quiz/{id}` | Get specific quiz by ID |

### API Response Format
```json
{
  "id": 1,
  "url": "https://en.wikipedia.org/wiki/Article",
  "title": "Article Title",
  "summary": "Article summary...",
  "key_entities": {
    "people": ["Person 1", "Person 2"],
    "organizations": ["Org 1", "Org 2"], 
    "locations": ["Location 1", "Location 2"]
  },
  "sections": ["Section 1", "Section 2"],
  "quiz": [
    {
      "question": "Question text?",
      "options": ["A", "B", "C", "D"],
      "answer": "A",
      "difficulty": "easy",
      "explanation": "Detailed explanation..."
    }
  ],
  "related_topics": ["Topic 1", "Topic 2"]
}
```

## 🚨 Troubleshooting

**Database Connection Error:**
- Ensure PostgreSQL is running
- Verify database `wiki_quiz` exists: `createdb -U postgres wiki_quiz`

**LLM Generation Fails:**
- Check your Google API key is valid and has Gemini access
- Ensure internet connection for API calls

**Frontend Can't Connect:**
- Verify backend is running on port 8000
- Check no other services are using ports 3000 or 8000

**Module Not Found Errors:**
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## 🎨 Features in Detail

### AI-Powered Quiz Generation
- Uses Google's Gemini 2.5 Flash model for intelligent question generation
- Generates 5-10 multiple choice questions per article
- Includes difficulty levels (easy, medium, hard)
- Provides detailed explanations grounded in article content
- Suggests related Wikipedia topics for further reading

### Smart Content Processing
- Extracts article title, summary, and key sections
- Identifies people, organizations, and locations mentioned
- Cleans HTML and removes citations for better AI processing
- Handles various Wikipedia article formats and structures

### Modern User Interface
- Responsive design works on desktop and mobile
- Real-time loading states and progress indicators
- Interactive quiz mode with scoring
- Modal-based history viewing
- Clean, professional styling with Tailwind CSS

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Wikipedia for providing free access to knowledge
- Google for the Gemini AI API
- The open-source community for amazing tools and libraries

---

**Made with ❤️ using FastAPI, React, and Google Gemini AI**