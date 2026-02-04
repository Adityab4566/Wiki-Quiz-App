/**
 * Main App component for Wiki Quiz App
 * Manages tab navigation between Generate Quiz and Past Quizzes
 */

import React, { useState } from 'react';
import GenerateQuiz from './components/GenerateQuiz';
import PastQuizzes from './components/PastQuizzes';
import { BookOpen, History } from 'lucide-react';

function App() {
  const [activeTab, setActiveTab] = useState('generate');

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-3">
              <BookOpen className="h-8 w-8 text-primary-600" />
              <h1 className="text-2xl font-bold text-gray-900">Wiki Quiz App</h1>
            </div>
            <p className="text-sm text-gray-600">
              Generate AI-powered quizzes from Wikipedia articles
            </p>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Tab Navigation */}
        <div className="flex space-x-1 bg-gray-200 p-1 rounded-lg mb-8 w-fit">
          <button
            onClick={() => setActiveTab('generate')}
            className={`tab-button flex items-center space-x-2 ${
              activeTab === 'generate' ? 'tab-active' : 'tab-inactive'
            }`}
          >
            <BookOpen className="h-4 w-4" />
            <span>Generate Quiz</span>
          </button>
          <button
            onClick={() => setActiveTab('history')}
            className={`tab-button flex items-center space-x-2 ${
              activeTab === 'history' ? 'tab-active' : 'tab-inactive'
            }`}
          >
            <History className="h-4 w-4" />
            <span>Past Quizzes</span>
          </button>
        </div>

        {/* Tab Content */}
        <div className="tab-content">
          {activeTab === 'generate' && <GenerateQuiz />}
          {activeTab === 'history' && <PastQuizzes />}
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <p className="text-center text-sm text-gray-600">
            Wiki Quiz App - Generate quizzes from Wikipedia articles using AI
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;