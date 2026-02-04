"""
Pydantic schemas for request/response validation in Wiki Quiz App.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, HttpUrl
from datetime import datetime


class QuizQuestionBase(BaseModel):
    """Base schema for quiz questions."""
    question: str
    options: List[str]
    answer: str
    explanation: str
    difficulty: str


class QuizQuestionCreate(QuizQuestionBase):
    """Schema for creating quiz questions."""
    pass


class QuizQuestion(QuizQuestionBase):
    """Schema for quiz question responses."""
    id: Optional[int] = None
    
    class Config:
        from_attributes = True


class RelatedTopicBase(BaseModel):
    """Base schema for related topics."""
    topic: str


class RelatedTopicCreate(RelatedTopicBase):
    """Schema for creating related topics."""
    pass


class RelatedTopic(RelatedTopicBase):
    """Schema for related topic responses."""
    id: int
    
    class Config:
        from_attributes = True


class ArticleBase(BaseModel):
    """Base schema for articles."""
    url: str
    title: str
    summary: Optional[str] = None
    sections: Optional[List[str]] = None
    key_entities: Optional[Dict[str, List[str]]] = None
    full_text: Optional[str] = None


class ArticleCreate(ArticleBase):
    """Schema for creating articles."""
    raw_html: Optional[str] = None


class Article(ArticleBase):
    """Schema for article responses."""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class QuizBase(BaseModel):
    """Base schema for quizzes."""
    pass


class QuizCreate(QuizBase):
    """Schema for creating quizzes."""
    article_id: int


class Quiz(QuizBase):
    """Schema for quiz responses."""
    id: int
    created_at: datetime
    questions: List[QuizQuestion] = []
    related_topics: List[RelatedTopic] = []
    
    class Config:
        from_attributes = True


class QuizGenerateRequest(BaseModel):
    """Schema for quiz generation requests."""
    url: HttpUrl


class QuizResponse(BaseModel):
    """Complete quiz response matching the required output format."""
    id: int
    url: str
    title: str
    summary: str
    key_entities: Dict[str, List[str]]
    sections: List[str]
    quiz: List[QuizQuestion]
    related_topics: List[str]


class QuizListResponse(BaseModel):
    """Schema for quiz list responses."""
    id: int
    title: str
    url: str
    created_at: datetime
    question_count: int
    
    class Config:
        from_attributes = True