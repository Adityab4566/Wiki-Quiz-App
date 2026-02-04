"""
LLM service for generating quizzes using LangChain and Gemini.
"""

import os
import json
import re
from typing import Dict, List, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
from prompt_templates import QUIZ_GENERATION_PROMPT, SHORT_ARTICLE_PROMPT, ERROR_RECOVERY_PROMPT

load_dotenv()


class QuizGenerator:
    """
    Service for generating quizzes using Gemini LLM via LangChain.
    """
    
    def __init__(self):
        """Initialize the quiz generator with Gemini model."""
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is required")
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=api_key,
            temperature=0.3,  # Lower temperature for more consistent output
            max_output_tokens=4000
        )
    
    def generate_quiz(self, article_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a quiz from article data using Gemini LLM.
        
        Args:
            article_data: Dictionary containing article information
            
        Returns:
            Dictionary containing quiz questions and related topics
            
        Raises:
            Exception: If LLM generation fails
        """
        try:
            # Create the prompt
            prompt = self._create_quiz_prompt(article_data)
            
            # Generate quiz using LLM
            message = HumanMessage(content=prompt)
            response = self.llm.invoke([message])
            
            # Parse the response
            quiz_data = self._parse_llm_response(response.content)
            
            return quiz_data
            
        except Exception as e:
            raise Exception(f"Failed to generate quiz: {str(e)}")
    
    def _create_quiz_prompt(self, article_data: Dict[str, Any]) -> str:
        """
        Create a detailed prompt for quiz generation using templates.
        
        Args:
            article_data: Article information
            
        Returns:
            Formatted prompt string
        """
        title = article_data.get('title', 'Unknown')
        summary = article_data.get('summary', '')
        full_text = article_data.get('full_text', '')
        sections = article_data.get('sections', [])
        
        # Truncate full text if too long (keep within token limits)
        if len(full_text) > 8000:
            full_text = full_text[:8000] + "..."
        
        # Choose appropriate prompt template based on content length
        if len(full_text) < 1000:
            prompt = SHORT_ARTICLE_PROMPT.format(
                title=title,
                summary=summary,
                full_text=full_text
            )
        else:
            sections_str = ', '.join(sections[:10]) if sections else 'No sections available'
            prompt = QUIZ_GENERATION_PROMPT.format(
                title=title,
                summary=summary,
                full_text=full_text,
                sections=sections_str
            )
        
        return prompt
    
    def _parse_llm_response(self, response_text: str) -> Dict[str, Any]:
        """
        Parse and validate LLM response.
        
        Args:
            response_text: Raw response from LLM
            
        Returns:
            Parsed quiz data
            
        Raises:
            ValueError: If response format is invalid
        """
        try:
            # Clean the response text
            cleaned_response = self._clean_json_response(response_text)
            
            # Parse JSON
            quiz_data = json.loads(cleaned_response)
            
            # Validate structure
            self._validate_quiz_data(quiz_data)
            
            return quiz_data
            
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON response from LLM: {str(e)}")
        except Exception as e:
            raise ValueError(f"Failed to parse LLM response: {str(e)}")
    
    def _clean_json_response(self, response_text: str) -> str:
        """
        Clean LLM response to extract valid JSON.
        
        Args:
            response_text: Raw response text
            
        Returns:
            Cleaned JSON string
        """
        # Remove any text before the first {
        start_idx = response_text.find('{')
        if start_idx == -1:
            raise ValueError("No JSON object found in response")
        
        # Remove any text after the last }
        end_idx = response_text.rfind('}')
        if end_idx == -1:
            raise ValueError("No complete JSON object found in response")
        
        json_text = response_text[start_idx:end_idx + 1]
        
        # Remove any markdown code block markers
        json_text = re.sub(r'```json\s*', '', json_text)
        json_text = re.sub(r'```\s*$', '', json_text)
        
        return json_text.strip()
    
    def _validate_quiz_data(self, quiz_data: Dict[str, Any]) -> None:
        """
        Validate the structure of quiz data.
        
        Args:
            quiz_data: Parsed quiz data
            
        Raises:
            ValueError: If data structure is invalid
        """
        if not isinstance(quiz_data, dict):
            raise ValueError("Quiz data must be a dictionary")
        
        if 'quiz' not in quiz_data:
            raise ValueError("Quiz data must contain 'quiz' key")
        
        if 'related_topics' not in quiz_data:
            raise ValueError("Quiz data must contain 'related_topics' key")
        
        quiz_questions = quiz_data['quiz']
        if not isinstance(quiz_questions, list) or len(quiz_questions) == 0:
            raise ValueError("Quiz must contain at least one question")
        
        # Validate each question
        for i, question in enumerate(quiz_questions):
            self._validate_question(question, i)
        
        # Validate related topics
        related_topics = quiz_data['related_topics']
        if not isinstance(related_topics, list):
            raise ValueError("Related topics must be a list")
    
    def _validate_question(self, question: Dict[str, Any], index: int) -> None:
        """
        Validate individual question structure.
        
        Args:
            question: Question data
            index: Question index for error reporting
            
        Raises:
            ValueError: If question structure is invalid
        """
        required_fields = ['question', 'options', 'answer', 'difficulty', 'explanation']
        
        for field in required_fields:
            if field not in question:
                raise ValueError(f"Question {index + 1} missing required field: {field}")
        
        # Validate options
        options = question['options']
        if not isinstance(options, list) or len(options) != 4:
            raise ValueError(f"Question {index + 1} must have exactly 4 options")
        
        # Validate answer is one of the options (case-insensitive and strip whitespace)
        answer = question['answer'].strip()
        options_cleaned = [opt.strip() for opt in options]
        
        # Check if answer is a letter (A, B, C, D) and convert to actual option
        if len(answer) == 1 and answer.upper() in ['A', 'B', 'C', 'D']:
            letter_index = ord(answer.upper()) - ord('A')
            if 0 <= letter_index < len(options_cleaned):
                question['answer'] = options_cleaned[letter_index]
                return  # Successfully converted letter to option
        
        # Try exact match first
        if answer not in options_cleaned:
            # Try case-insensitive match
            answer_lower = answer.lower()
            options_lower = [opt.lower() for opt in options_cleaned]
            if answer_lower not in options_lower:
                # Try to find the closest match
                for i, opt in enumerate(options_cleaned):
                    if answer.lower() in opt.lower() or opt.lower() in answer.lower():
                        question['answer'] = opt  # Update to exact match
                        break
                else:
                    raise ValueError(f"Question {index + 1} answer '{answer}' must be one of the options: {options}")
        
        # Validate difficulty
        difficulty = question['difficulty']
        if difficulty not in ['easy', 'medium', 'hard']:
            raise ValueError(f"Question {index + 1} difficulty must be 'easy', 'medium', or 'hard'")
        
        # Validate text fields are not empty
        for field in ['question', 'answer', 'explanation']:
            if not isinstance(question[field], str) or not question[field].strip():
                raise ValueError(f"Question {index + 1} {field} cannot be empty")