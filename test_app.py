#!/usr/bin/env python3
"""
Test script for Wiki Quiz App
Tests API endpoints and validates responses
"""

import requests
import json
import time
import sys
from typing import Dict, Any

# Configuration
BASE_URL = "http://localhost:8000"
TEST_URLS = [
    "https://en.wikipedia.org/wiki/Artificial_intelligence",
    "https://en.wikipedia.org/wiki/Solar_System",
    "https://en.wikipedia.org/wiki/World_War_II"
]

class WikiQuizTester:
    """Test suite for Wiki Quiz App API."""
    
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.timeout = 60  # 60 seconds timeout
        
    def test_health_check(self) -> bool:
        """Test if the API is running."""
        print("Testing API health check...")
        try:
            response = self.session.get(f"{self.base_url}/")
            if response.status_code == 200:
                print("✓ API is running")
                return True
            else:
                print(f"✗ API health check failed: {response.status_code}")
                return False
        except requests.RequestException as e:
            print(f"✗ Cannot connect to API: {e}")
            return False
    
    def test_generate_quiz(self, url: str) -> Dict[Any, Any]:
        """Test quiz generation endpoint."""
        print(f"\nTesting quiz generation for: {url}")
        
        try:
            payload = {"url": url}
            response = self.session.post(
                f"{self.base_url}/generate-quiz",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                quiz_data = response.json()
                self.validate_quiz_structure(quiz_data)
                print(f"✓ Quiz generated successfully (ID: {quiz_data.get('id')})")
                print(f"  - Title: {quiz_data.get('title')}")
                print(f"  - Questions: {len(quiz_data.get('quiz', []))}")
                print(f"  - Related topics: {len(quiz_data.get('related_topics', []))}")
                return quiz_data
            else:
                print(f"✗ Quiz generation failed: {response.status_code}")
                print(f"  Error: {response.text}")
                return {}
                
        except requests.RequestException as e:
            print(f"✗ Request failed: {e}")
            return {}
    
    def validate_quiz_structure(self, quiz_data: Dict[Any, Any]) -> bool:
        """Validate the structure of quiz response."""
        required_fields = ['id', 'url', 'title', 'summary', 'key_entities', 'sections', 'quiz', 'related_topics']
        
        for field in required_fields:
            if field not in quiz_data:
                print(f"✗ Missing required field: {field}")
                return False
        
        # Validate quiz questions
        quiz_questions = quiz_data.get('quiz', [])
        if not isinstance(quiz_questions, list) or len(quiz_questions) == 0:
            print("✗ Quiz must contain at least one question")
            return False
        
        for i, question in enumerate(quiz_questions):
            if not self.validate_question_structure(question, i):
                return False
        
        # Validate key entities structure
        key_entities = quiz_data.get('key_entities', {})
        if not isinstance(key_entities, dict):
            print("✗ key_entities must be a dictionary")
            return False
        
        expected_entity_types = ['people', 'organizations', 'locations']
        for entity_type in expected_entity_types:
            if entity_type not in key_entities:
                print(f"✗ Missing entity type: {entity_type}")
                return False
            if not isinstance(key_entities[entity_type], list):
                print(f"✗ Entity type {entity_type} must be a list")
                return False
        
        print("✓ Quiz structure is valid")
        return True
    
    def validate_question_structure(self, question: Dict[Any, Any], index: int) -> bool:
        """Validate individual question structure."""
        required_fields = ['question', 'options', 'answer', 'difficulty', 'explanation']
        
        for field in required_fields:
            if field not in question:
                print(f"✗ Question {index + 1} missing field: {field}")
                return False
        
        # Validate options
        options = question.get('options', [])
        if not isinstance(options, list) or len(options) != 4:
            print(f"✗ Question {index + 1} must have exactly 4 options")
            return False
        
        # Validate answer is one of the options
        answer = question.get('answer')
        if answer not in options:
            print(f"✗ Question {index + 1} answer must be one of the options")
            return False
        
        # Validate difficulty
        difficulty = question.get('difficulty')
        if difficulty not in ['easy', 'medium', 'hard']:
            print(f"✗ Question {index + 1} difficulty must be 'easy', 'medium', or 'hard'")
            return False
        
        return True
    
    def test_get_quizzes(self) -> bool:
        """Test get all quizzes endpoint."""
        print("\nTesting get all quizzes...")
        
        try:
            response = self.session.get(f"{self.base_url}/quizzes")
            
            if response.status_code == 200:
                quizzes = response.json()
                if isinstance(quizzes, list):
                    print(f"✓ Retrieved {len(quizzes)} quizzes")
                    return True
                else:
                    print("✗ Response should be a list")
                    return False
            else:
                print(f"✗ Get quizzes failed: {response.status_code}")
                return False
                
        except requests.RequestException as e:
            print(f"✗ Request failed: {e}")
            return False
    
    def test_get_quiz_by_id(self, quiz_id: int) -> bool:
        """Test get specific quiz endpoint."""
        print(f"\nTesting get quiz by ID: {quiz_id}")
        
        try:
            response = self.session.get(f"{self.base_url}/quiz/{quiz_id}")
            
            if response.status_code == 200:
                quiz_data = response.json()
                if self.validate_quiz_structure(quiz_data):
                    print(f"✓ Retrieved quiz {quiz_id} successfully")
                    return True
                else:
                    return False
            elif response.status_code == 404:
                print(f"✓ Quiz {quiz_id} not found (expected for non-existent ID)")
                return True
            else:
                print(f"✗ Get quiz failed: {response.status_code}")
                return False
                
        except requests.RequestException as e:
            print(f"✗ Request failed: {e}")
            return False
    
    def test_error_handling(self) -> bool:
        """Test error handling with invalid inputs."""
        print("\nTesting error handling...")
        
        # Test invalid URL
        invalid_urls = [
            "https://google.com",  # Non-Wikipedia URL
            "not-a-url",  # Invalid URL format
            "https://en.wikipedia.org/wiki/NonExistentPage123456"  # Non-existent page
        ]
        
        for url in invalid_urls:
            try:
                payload = {"url": url}
                response = self.session.post(
                    f"{self.base_url}/generate-quiz",
                    json=payload,
                    headers={"Content-Type": "application/json"}
                )
                
                if response.status_code in [400, 404, 500]:
                    print(f"✓ Properly handled invalid URL: {url}")
                else:
                    print(f"✗ Should have rejected invalid URL: {url}")
                    return False
                    
            except requests.RequestException as e:
                print(f"✗ Request failed: {e}")
                return False
        
        return True
    
    def run_full_test_suite(self) -> bool:
        """Run the complete test suite."""
        print("=" * 60)
        print("Wiki Quiz App Test Suite")
        print("=" * 60)
        
        # Test API health
        if not self.test_health_check():
            print("\n✗ API is not running. Please start the backend server.")
            return False
        
        # Test quiz generation
        generated_quiz_ids = []
        for url in TEST_URLS:
            quiz_data = self.test_generate_quiz(url)
            if quiz_data and 'id' in quiz_data:
                generated_quiz_ids.append(quiz_data['id'])
            else:
                print(f"✗ Failed to generate quiz for {url}")
                return False
            
            # Add delay between requests to avoid rate limiting
            time.sleep(2)
        
        # Test get all quizzes
        if not self.test_get_quizzes():
            return False
        
        # Test get quiz by ID
        if generated_quiz_ids:
            if not self.test_get_quiz_by_id(generated_quiz_ids[0]):
                return False
        
        # Test non-existent quiz ID
        if not self.test_get_quiz_by_id(99999):
            return False
        
        # Test error handling
        if not self.test_error_handling():
            return False
        
        print("\n" + "=" * 60)
        print("🎉 All tests passed!")
        print("=" * 60)
        return True

def main():
    """Main test function."""
    if len(sys.argv) > 1:
        base_url = sys.argv[1]
    else:
        base_url = BASE_URL
    
    tester = WikiQuizTester(base_url)
    
    success = tester.run_full_test_suite()
    
    if not success:
        print("\n❌ Some tests failed!")
        sys.exit(1)
    else:
        print("\n✅ All tests completed successfully!")

if __name__ == "__main__":
    main()