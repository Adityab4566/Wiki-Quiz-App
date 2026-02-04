"""
LangChain prompt templates for quiz generation.
Contains structured prompts for different types of content.
"""

from langchain_core.prompts import PromptTemplate

# Main quiz generation prompt template
QUIZ_GENERATION_PROMPT = PromptTemplate(
    input_variables=["title", "summary", "full_text", "sections"],
    template="""
You are an expert quiz generator. Create a comprehensive quiz based on the following Wikipedia article.

ARTICLE TITLE: {title}

ARTICLE SUMMARY: {summary}

ARTICLE SECTIONS: {sections}

ARTICLE CONTENT:
{full_text}

INSTRUCTIONS:
1. Generate 5-10 multiple choice questions (MCQs) based STRICTLY on the article content
2. Each question must have exactly 4 options (A, B, C, D)
3. Include the correct answer and a detailed explanation
4. Assign difficulty levels: easy, medium, or hard
5. Suggest 5-8 related Wikipedia topics for further reading
6. Ground all answers in the provided article content - do not use external knowledge
7. Make questions diverse, covering different aspects of the article

DIFFICULTY GUIDELINES:
- Easy: Basic facts, definitions, simple recall
- Medium: Relationships, comparisons, understanding concepts
- Hard: Analysis, synthesis, complex reasoning

OUTPUT FORMAT:
Return ONLY valid JSON in this exact structure:

{{
    "quiz": [
        {{
            "question": "Question text here?",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A",
            "difficulty": "easy",
            "explanation": "Detailed explanation based on article content"
        }}
    ],
    "related_topics": ["Topic 1", "Topic 2", "Topic 3", "Topic 4", "Topic 5"]
}}

IMPORTANT:
- Return ONLY the JSON object, no additional text
- Ensure all questions are answerable from the article content
- Make explanations reference specific parts of the article
- Vary difficulty levels across questions
- Related topics should be genuinely related to the article subject
- Do not include any markdown formatting or code blocks
"""
)

# Fallback prompt for shorter articles
SHORT_ARTICLE_PROMPT = PromptTemplate(
    input_variables=["title", "summary", "full_text"],
    template="""
Create a quiz from this Wikipedia article. The article is relatively short, so focus on the key information.

TITLE: {title}
SUMMARY: {summary}
CONTENT: {full_text}

Generate 3-5 multiple choice questions with 4 options each. Include difficulty levels and explanations.
Also suggest 3-5 related topics.

Return only valid JSON in this format:
{{
    "quiz": [
        {{
            "question": "Question?",
            "options": ["A", "B", "C", "D"],
            "answer": "A",
            "difficulty": "easy",
            "explanation": "Explanation based on article"
        }}
    ],
    "related_topics": ["Topic1", "Topic2", "Topic3"]
}}
"""
)

# Error recovery prompt for when initial generation fails
ERROR_RECOVERY_PROMPT = PromptTemplate(
    input_variables=["title", "summary"],
    template="""
Generate a basic quiz from this Wikipedia article information:

TITLE: {title}
SUMMARY: {summary}

Create 3 simple multiple choice questions based on this information.

Return only valid JSON:
{{
    "quiz": [
        {{
            "question": "What is the main topic of this article?",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A",
            "difficulty": "easy",
            "explanation": "Basic explanation"
        }}
    ],
    "related_topics": ["Related Topic 1", "Related Topic 2"]
}}
"""
)

# Prompt for validating and fixing malformed JSON responses
JSON_FIX_PROMPT = PromptTemplate(
    input_variables=["malformed_json"],
    template="""
Fix this malformed JSON to match the required quiz format:

{malformed_json}

Return only valid JSON in this exact structure:
{{
    "quiz": [
        {{
            "question": "Question text?",
            "options": ["A", "B", "C", "D"],
            "answer": "A",
            "difficulty": "easy|medium|hard",
            "explanation": "Explanation text"
        }}
    ],
    "related_topics": ["Topic1", "Topic2"]
}}
"""
)