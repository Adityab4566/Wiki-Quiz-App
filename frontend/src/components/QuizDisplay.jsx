/**
 * QuizDisplay component - Displays quiz content in card format
 * Shows article details, quiz questions, and related topics
 */

import React, { useState } from 'react';
import { 
  ExternalLink, 
  Users, 
  Building, 
  MapPin, 
  BookOpen, 
  Brain,
  Eye,
  EyeOff,
  CheckCircle,
  XCircle
} from 'lucide-react';

const QuizDisplay = ({ quiz }) => {
  const [showAnswers, setShowAnswers] = useState(true);
  const [userAnswers, setUserAnswers] = useState({});
  const [quizMode, setQuizMode] = useState(false); // false = study mode, true = quiz mode

  if (!quiz) return null;

  /**
   * Get difficulty badge styling
   */
  const getDifficultyBadge = (difficulty) => {
    const styles = {
      easy: 'bg-green-100 text-green-800',
      medium: 'bg-yellow-100 text-yellow-800',
      hard: 'bg-red-100 text-red-800'
    };
    return styles[difficulty] || styles.medium;
  };

  /**
   * Handle answer selection in quiz mode
   */
  const handleAnswerSelect = (questionIndex, selectedAnswer) => {
    if (!quizMode) return;
    
    setUserAnswers(prev => ({
      ...prev,
      [questionIndex]: selectedAnswer
    }));
  };

  /**
   * Calculate quiz score
   */
  const calculateScore = () => {
    const totalQuestions = quiz.quiz.length;
    const correctAnswers = quiz.quiz.filter((q, index) => 
      userAnswers[index] === q.answer
    ).length;
    return { correct: correctAnswers, total: totalQuestions };
  };

  const score = calculateScore();

  return (
    <div className="space-y-6">
      {/* Article Information Card */}
      <div className="card">
        <div className="flex items-start justify-between mb-4">
          <div>
            <h2 className="text-2xl font-bold text-gray-900 mb-2">{quiz.title}</h2>
            <a
              href={quiz.url}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center space-x-1 text-primary-600 hover:text-primary-700 text-sm"
            >
              <span>View Original Article</span>
              <ExternalLink className="h-3 w-3" />
            </a>
          </div>
          <div className="text-right">
            <div className="text-sm text-gray-500">Quiz ID: {quiz.id}</div>
            <div className="text-sm text-gray-500">{quiz.quiz.length} Questions</div>
          </div>
        </div>

        {/* Article Summary */}
        {quiz.summary && (
          <div className="mb-6">
            <h3 className="text-lg font-semibold text-gray-900 mb-2">Summary</h3>
            <p className="text-gray-700 leading-relaxed">{quiz.summary}</p>
          </div>
        )}

        {/* Article Sections */}
        {quiz.sections && quiz.sections.length > 0 && (
          <div className="mb-6">
            <h3 className="text-lg font-semibold text-gray-900 mb-3">Article Sections</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
              {quiz.sections.map((section, index) => (
                <div key={index} className="flex items-center space-x-2 text-sm text-gray-600">
                  <BookOpen className="h-3 w-3 flex-shrink-0" />
                  <span>{section}</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Key Entities */}
        {quiz.key_entities && (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {/* People */}
            {quiz.key_entities.people && quiz.key_entities.people.length > 0 && (
              <div>
                <h4 className="flex items-center space-x-2 text-sm font-medium text-gray-900 mb-2">
                  <Users className="h-4 w-4" />
                  <span>People</span>
                </h4>
                <div className="space-y-1">
                  {quiz.key_entities.people.slice(0, 5).map((person, index) => (
                    <div key={index} className="text-xs text-gray-600 bg-gray-50 px-2 py-1 rounded">
                      {person}
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Organizations */}
            {quiz.key_entities.organizations && quiz.key_entities.organizations.length > 0 && (
              <div>
                <h4 className="flex items-center space-x-2 text-sm font-medium text-gray-900 mb-2">
                  <Building className="h-4 w-4" />
                  <span>Organizations</span>
                </h4>
                <div className="space-y-1">
                  {quiz.key_entities.organizations.slice(0, 5).map((org, index) => (
                    <div key={index} className="text-xs text-gray-600 bg-gray-50 px-2 py-1 rounded">
                      {org}
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Locations */}
            {quiz.key_entities.locations && quiz.key_entities.locations.length > 0 && (
              <div>
                <h4 className="flex items-center space-x-2 text-sm font-medium text-gray-900 mb-2">
                  <MapPin className="h-4 w-4" />
                  <span>Locations</span>
                </h4>
                <div className="space-y-1">
                  {quiz.key_entities.locations.slice(0, 5).map((location, index) => (
                    <div key={index} className="text-xs text-gray-600 bg-gray-50 px-2 py-1 rounded">
                      {location}
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Quiz Controls */}
      <div className="card">
        <div className="flex items-center justify-between">
          <h3 className="text-xl font-bold text-gray-900 flex items-center space-x-2">
            <Brain className="h-5 w-5" />
            <span>Quiz Questions</span>
          </h3>
          
          <div className="flex items-center space-x-4">
            {/* Quiz Mode Toggle */}
            <div className="flex items-center space-x-2">
              <span className="text-sm text-gray-600">Mode:</span>
              <button
                onClick={() => {
                  setQuizMode(!quizMode);
                  setShowAnswers(!quizMode);
                  setUserAnswers({});
                }}
                className={`px-3 py-1 rounded-full text-xs font-medium transition-colors ${
                  quizMode 
                    ? 'bg-blue-100 text-blue-800' 
                    : 'bg-gray-100 text-gray-800'
                }`}
              >
                {quizMode ? 'Quiz Mode' : 'Study Mode'}
              </button>
            </div>

            {/* Show/Hide Answers Toggle (Study Mode Only) */}
            {!quizMode && (
              <button
                onClick={() => setShowAnswers(!showAnswers)}
                className="flex items-center space-x-2 text-sm text-gray-600 hover:text-gray-800"
              >
                {showAnswers ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
                <span>{showAnswers ? 'Hide' : 'Show'} Answers</span>
              </button>
            )}
          </div>
        </div>

        {/* Quiz Score (Quiz Mode Only) */}
        {quizMode && Object.keys(userAnswers).length > 0 && (
          <div className="mt-4 p-4 bg-blue-50 rounded-lg">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-blue-900">
                Progress: {Object.keys(userAnswers).length} / {quiz.quiz.length} answered
              </span>
              {Object.keys(userAnswers).length === quiz.quiz.length && (
                <span className="text-sm font-medium text-blue-900">
                  Score: {score.correct} / {score.total} ({Math.round((score.correct / score.total) * 100)}%)
                </span>
              )}
            </div>
          </div>
        )}
      </div>

      {/* Quiz Questions */}
      <div className="space-y-4">
        {quiz.quiz.map((question, index) => (
          <div key={index} className="card">
            <div className="flex items-start justify-between mb-4">
              <h4 className="text-lg font-medium text-gray-900 flex-1 pr-4">
                {index + 1}. {question.question}
              </h4>
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${getDifficultyBadge(question.difficulty)}`}>
                {question.difficulty}
              </span>
            </div>

            {/* Answer Options */}
            <div className="space-y-2 mb-4">
              {question.options.map((option, optionIndex) => {
                const isCorrect = option === question.answer;
                const isSelected = userAnswers[index] === option;
                const showResult = quizMode && userAnswers[index];
                
                let optionClass = 'p-3 border rounded-lg transition-colors cursor-pointer ';
                
                if (quizMode) {
                  if (showResult) {
                    if (isCorrect) {
                      optionClass += 'border-green-500 bg-green-50 text-green-800';
                    } else if (isSelected && !isCorrect) {
                      optionClass += 'border-red-500 bg-red-50 text-red-800';
                    } else {
                      optionClass += 'border-gray-200 bg-gray-50 text-gray-600';
                    }
                  } else {
                    if (isSelected) {
                      optionClass += 'border-blue-500 bg-blue-50 text-blue-800';
                    } else {
                      optionClass += 'border-gray-200 hover:border-gray-300 hover:bg-gray-50';
                    }
                  }
                } else {
                  // Study mode
                  if (showAnswers && isCorrect) {
                    optionClass += 'border-green-500 bg-green-50 text-green-800';
                  } else {
                    optionClass += 'border-gray-200 bg-gray-50';
                  }
                }

                return (
                  <div
                    key={optionIndex}
                    className={optionClass}
                    onClick={() => handleAnswerSelect(index, option)}
                  >
                    <div className="flex items-center justify-between">
                      <span className="flex-1">{option}</span>
                      {showAnswers && !quizMode && isCorrect && (
                        <CheckCircle className="h-4 w-4 text-green-600" />
                      )}
                      {quizMode && showResult && (
                        <>
                          {isCorrect && <CheckCircle className="h-4 w-4 text-green-600" />}
                          {isSelected && !isCorrect && <XCircle className="h-4 w-4 text-red-600" />}
                        </>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>

            {/* Explanation */}
            {(showAnswers || (quizMode && userAnswers[index])) && (
              <div className="border-t pt-4">
                <h5 className="font-medium text-gray-900 mb-2">Explanation:</h5>
                <p className="text-gray-700 text-sm leading-relaxed">{question.explanation}</p>
                {showAnswers && (
                  <p className="text-sm text-green-700 mt-2 font-medium">
                    Correct Answer: {question.answer}
                  </p>
                )}
              </div>
            )}
          </div>
        ))}
      </div>

      {/* Related Topics */}
      {quiz.related_topics && quiz.related_topics.length > 0 && (
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Related Topics</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
            {quiz.related_topics.map((topic, index) => (
              <div
                key={index}
                className="flex items-center space-x-2 p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
              >
                <BookOpen className="h-4 w-4 text-gray-500 flex-shrink-0" />
                <span className="text-sm text-gray-700">{topic}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default QuizDisplay;