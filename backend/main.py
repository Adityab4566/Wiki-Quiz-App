"""
FastAPI main application for Wiki Quiz App.
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import logging

from database import get_db, engine
from models import Base, Article, Quiz, QuizQuestion, RelatedTopic
from schemas import (
    QuizGenerateRequest, QuizResponse, QuizListResponse,
    ArticleCreate, QuizCreate, QuizQuestionCreate, RelatedTopicCreate
)
from scraper import WikipediaScraper
from llm_service import QuizGenerator

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Wiki Quiz App API",
    description="Generate quizzes from Wikipedia articles using AI",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
scraper = WikipediaScraper()
quiz_generator = QuizGenerator()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Wiki Quiz App API",
        "version": "1.0.0",
        "endpoints": {
            "generate_quiz": "POST /generate-quiz",
            "get_quizzes": "GET /quizzes",
            "get_quiz": "GET /quiz/{id}"
        }
    }


@app.post("/generate-quiz", response_model=QuizResponse)
async def generate_quiz(
    request: QuizGenerateRequest,
    db: Session = Depends(get_db)
):
    """
    Generate a quiz from a Wikipedia article URL.
    
    Args:
        request: Request containing Wikipedia URL
        db: Database session
        
    Returns:
        Complete quiz response with questions and related topics
        
    Raises:
        HTTPException: If URL is invalid, scraping fails, or LLM generation fails
    """
    try:
        url = str(request.url)
        logger.info(f"Generating quiz for URL: {url}")
        
        # Check if article already exists in database
        existing_article = db.query(Article).filter(Article.url == url).first()
        
        if existing_article:
            logger.info(f"Article already exists in database: {existing_article.id}")
            article = existing_article
        else:
            # Scrape the Wikipedia article
            logger.info("Scraping Wikipedia article...")
            try:
                article_data = scraper.scrape_article(url)
            except ValueError as e:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Invalid URL: {str(e)}"
                )
            except Exception as e:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail=f"Failed to scrape article: {str(e)}"
                )
            
            # Save article to database
            article = Article(
                url=article_data['url'],
                title=article_data['title'],
                summary=article_data['summary'],
                sections=article_data['sections'],
                key_entities=article_data['key_entities'],
                full_text=article_data['full_text'],
                raw_html=article_data.get('raw_html')
            )
            db.add(article)
            db.commit()
            db.refresh(article)
            logger.info(f"Article saved to database: {article.id}")
        
        # Generate quiz using LLM
        logger.info("Generating quiz with LLM...")
        try:
            quiz_data = quiz_generator.generate_quiz({
                'title': article.title,
                'summary': article.summary,
                'full_text': article.full_text,
                'sections': article.sections or []
            })
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to generate quiz: {str(e)}"
            )
        
        # Save quiz to database
        quiz = Quiz(article_id=article.id)
        db.add(quiz)
        db.commit()
        db.refresh(quiz)
        
        # Save quiz questions
        for question_data in quiz_data['quiz']:
            question = QuizQuestion(
                quiz_id=quiz.id,
                question=question_data['question'],
                options=question_data['options'],
                answer=question_data['answer'],
                explanation=question_data['explanation'],
                difficulty=question_data['difficulty']
            )
            db.add(question)
        
        # Save related topics
        for topic in quiz_data['related_topics']:
            related_topic = RelatedTopic(
                quiz_id=quiz.id,
                topic=topic
            )
            db.add(related_topic)
        
        db.commit()
        
        # Refresh quiz with relationships
        db.refresh(quiz)
        
        logger.info(f"Quiz generated successfully: {quiz.id}")
        
        # Format response according to required structure
        response = QuizResponse(
            id=quiz.id,
            url=article.url,
            title=article.title,
            summary=article.summary or "",
            key_entities=article.key_entities or {"people": [], "organizations": [], "locations": []},
            sections=article.sections or [],
            quiz=[
                {
                    "question": q.question,
                    "options": q.options,
                    "answer": q.answer,
                    "difficulty": q.difficulty,
                    "explanation": q.explanation
                }
                for q in quiz.questions
            ],
            related_topics=[rt.topic for rt in quiz.related_topics]
        )
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error generating quiz: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )


@app.get("/quizzes", response_model=List[QuizListResponse])
async def get_quizzes(db: Session = Depends(get_db)):
    """
    Get all quizzes from the database.
    
    Args:
        db: Database session
        
    Returns:
        List of quiz summaries for history display
    """
    try:
        quizzes = db.query(Quiz).join(Article).order_by(Quiz.created_at.desc()).all()
        
        response = []
        for quiz in quizzes:
            response.append(QuizListResponse(
                id=quiz.id,
                title=quiz.article.title,
                url=quiz.article.url,
                created_at=quiz.created_at,
                question_count=len(quiz.questions)
            ))
        
        return response
        
    except Exception as e:
        logger.error(f"Error fetching quizzes: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch quizzes"
        )


@app.get("/quiz/{quiz_id}", response_model=QuizResponse)
async def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    """
    Get a specific quiz by ID.
    
    Args:
        quiz_id: Quiz ID
        db: Database session
        
    Returns:
        Complete quiz data
        
    Raises:
        HTTPException: If quiz not found
    """
    try:
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        
        if not quiz:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Quiz not found"
            )
        
        # Format response according to required structure
        response = QuizResponse(
            id=quiz.id,
            url=quiz.article.url,
            title=quiz.article.title,
            summary=quiz.article.summary or "",
            key_entities=quiz.article.key_entities or {"people": [], "organizations": [], "locations": []},
            sections=quiz.article.sections or [],
            quiz=[
                {
                    "question": q.question,
                    "options": q.options,
                    "answer": q.answer,
                    "difficulty": q.difficulty,
                    "explanation": q.explanation
                }
                for q in quiz.questions
            ],
            related_topics=[rt.topic for rt in quiz.related_topics]
        )
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching quiz {quiz_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch quiz"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)