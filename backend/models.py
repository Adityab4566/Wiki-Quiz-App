"""
SQLAlchemy models for Wiki Quiz App database tables.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Article(Base):
    """
    Model for storing Wikipedia article information.
    Prevents duplicate scraping by caching article data.
    """
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True, nullable=False)
    title = Column(String, nullable=False)
    summary = Column(Text)
    sections = Column(JSON)  # Store sections as JSON array
    key_entities = Column(JSON)  # Store entities (people, orgs, locations)
    full_text = Column(Text)  # Cleaned full article text
    raw_html = Column(Text)  # Optional: store raw HTML
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationship to quizzes
    quizzes = relationship("Quiz", back_populates="article")


class Quiz(Base):
    """
    Model for storing generated quizzes.
    Links to the source article and contains quiz metadata.
    """
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    article_id = Column(Integer, ForeignKey("articles.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    article = relationship("Article", back_populates="quizzes")
    questions = relationship("QuizQuestion", back_populates="quiz", cascade="all, delete-orphan")
    related_topics = relationship("RelatedTopic", back_populates="quiz", cascade="all, delete-orphan")


class QuizQuestion(Base):
    """
    Model for storing individual quiz questions.
    Each question belongs to a quiz and contains MCQ data.
    """
    __tablename__ = "quiz_questions"

    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    question = Column(Text, nullable=False)
    options = Column(JSON, nullable=False)  # Array of 4 options
    answer = Column(String, nullable=False)  # Correct answer
    explanation = Column(Text, nullable=False)
    difficulty = Column(String, nullable=False)  # easy, medium, hard
    
    # Relationship
    quiz = relationship("Quiz", back_populates="questions")


class RelatedTopic(Base):
    """
    Model for storing related Wikipedia topics suggested by LLM.
    """
    __tablename__ = "related_topics"

    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    topic = Column(String, nullable=False)
    
    # Relationship
    quiz = relationship("Quiz", back_populates="related_topics")