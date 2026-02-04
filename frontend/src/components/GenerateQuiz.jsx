/**
 * GenerateQuiz component - Main tab for generating new quizzes
 * Handles URL input, quiz generation, and displays results
 */

import React, { useState } from 'react';
import { generateQuiz } from '../services/api';
import QuizDisplay from './QuizDisplay';
import LoadingSpinner from './LoadingSpinner';
import { ExternalLink, AlertCircle, CheckCircle } from 'lucide-react';

const GenerateQuiz = () => {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [quiz, setQuiz] = useState(null);
  const [error, setError] = useState('');

  /**
   * Validate Wikipedia URL format
   */
  const isValidWikipediaUrl = (url) => {
    try {
      const urlObj = new URL(url);
      return urlObj.hostname.includes('wikipedia.org');
    } catch {
      return false;
    }
  };

  /**
   * Handle quiz generation
   */
  const handleGenerateQuiz = async (e) => {
    e.preventDefault();
    
    if (!url.trim()) {
      setError('Please enter a Wikipedia URL');
      return;
    }

    if (!isValidWikipediaUrl(url)) {
      setError('Please enter a valid Wikipedia URL (e.g., https://en.wikipedia.org/wiki/Article_Name)');
      return;
    }

    setLoading(true);
    setError('');
    setQuiz(null);

    try {
      const quizData = await generateQuiz(url);
      setQuiz(quizData);
    } catch (err) {
      setError(err.message || 'Failed to generate quiz. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  /**
   * Clear current quiz and start over
   */
  const handleStartOver = () => {
    setQuiz(null);
    setUrl('');
    setError('');
  };

  return (
    <div className="space-y-6">
      {/* URL Input Form */}
      {!quiz && (
        <div className="card max-w-2xl">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">
            Generate Quiz from Wikipedia
          </h2>
          <p className="text-gray-600 mb-6">
            Enter a Wikipedia article URL to generate an AI-powered quiz with multiple choice questions.
          </p>

          <form onSubmit={handleGenerateQuiz} className="space-y-4">
            <div>
              <label htmlFor="url" className="block text-sm font-medium text-gray-700 mb-2">
                Wikipedia Article URL
              </label>
              <div className="relative">
                <input
                  type="url"
                  id="url"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  placeholder="https://en.wikipedia.org/wiki/Article_Name"
                  className="input-field pr-10"
                  disabled={loading}
                />
                <ExternalLink className="absolute right-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
              </div>
            </div>

            {error && (
              <div className="flex items-center space-x-2 text-red-600 bg-red-50 p-3 rounded-lg">
                <AlertCircle className="h-4 w-4 flex-shrink-0" />
                <span className="text-sm">{error}</span>
              </div>
            )}

            <button
              type="submit"
              disabled={loading || !url.trim()}
              className="btn-primary w-full flex items-center justify-center space-x-2"
            >
              {loading ? (
                <>
                  <LoadingSpinner size="sm" />
                  <span>Generating Quiz...</span>
                </>
              ) : (
                <>
                  <CheckCircle className="h-4 w-4" />
                  <span>Generate Quiz</span>
                </>
              )}
            </button>
          </form>

          {/* Sample URLs */}
          <div className="mt-6 p-4 bg-gray-50 rounded-lg">
            <h3 className="text-sm font-medium text-gray-700 mb-2">Try these sample articles:</h3>
            <div className="space-y-1">
              {[
                'https://en.wikipedia.org/wiki/Artificial_intelligence',
                'https://en.wikipedia.org/wiki/Solar_System',
                'https://en.wikipedia.org/wiki/World_War_II'
              ].map((sampleUrl) => (
                <button
                  key={sampleUrl}
                  onClick={() => setUrl(sampleUrl)}
                  className="text-sm text-primary-600 hover:text-primary-700 block truncate w-full text-left"
                  disabled={loading}
                >
                  {sampleUrl}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Loading State */}
      {loading && (
        <div className="card text-center">
          <LoadingSpinner size="lg" />
          <h3 className="text-lg font-medium text-gray-900 mt-4">Generating Your Quiz</h3>
          <p className="text-gray-600 mt-2">
            We're scraping the Wikipedia article and creating quiz questions using AI. This may take a moment...
          </p>
          <div className="mt-4 text-sm text-gray-500">
            <div className="flex items-center justify-center space-x-4">
              <span>📄 Scraping article</span>
              <span>🤖 Generating questions</span>
              <span>💾 Saving to database</span>
            </div>
          </div>
        </div>
      )}

      {/* Quiz Results */}
      {quiz && (
        <div className="space-y-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2 text-green-600">
              <CheckCircle className="h-5 w-5" />
              <span className="font-medium">Quiz Generated Successfully!</span>
            </div>
            <button
              onClick={handleStartOver}
              className="btn-secondary"
            >
              Generate Another Quiz
            </button>
          </div>
          
          <QuizDisplay quiz={quiz} />
        </div>
      )}
    </div>
  );
};

export default GenerateQuiz;