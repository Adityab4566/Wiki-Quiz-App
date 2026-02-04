/**
 * PastQuizzes component - History tab showing all previous quizzes
 * Displays quiz list with details modal functionality
 */

import React, { useState, useEffect } from 'react';
import { getPastQuizzes, getQuizById } from '../services/api';
import QuizDisplay from './QuizDisplay';
import LoadingSpinner from './LoadingSpinner';
import { 
  Calendar, 
  ExternalLink, 
  Eye, 
  AlertCircle, 
  RefreshCw,
  BookOpen,
  X
} from 'lucide-react';

const PastQuizzes = () => {
  const [quizzes, setQuizzes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [selectedQuiz, setSelectedQuiz] = useState(null);
  const [modalLoading, setModalLoading] = useState(false);
  const [showModal, setShowModal] = useState(false);

  /**
   * Load past quizzes on component mount
   */
  useEffect(() => {
    loadQuizzes();
  }, []);

  /**
   * Fetch all past quizzes from API
   */
  const loadQuizzes = async () => {
    try {
      setLoading(true);
      setError('');
      const data = await getPastQuizzes();
      setQuizzes(data);
    } catch (err) {
      setError(err.message || 'Failed to load quiz history');
    } finally {
      setLoading(false);
    }
  };

  /**
   * Load and display quiz details in modal
   */
  const handleViewQuiz = async (quizId) => {
    try {
      setModalLoading(true);
      setShowModal(true);
      const quizData = await getQuizById(quizId);
      setSelectedQuiz(quizData);
    } catch (err) {
      setError(err.message || 'Failed to load quiz details');
      setShowModal(false);
    } finally {
      setModalLoading(false);
    }
  };

  /**
   * Close modal and reset selected quiz
   */
  const handleCloseModal = () => {
    setShowModal(false);
    setSelectedQuiz(null);
  };

  /**
   * Format date for display
   */
  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  /**
   * Truncate URL for display
   */
  const truncateUrl = (url, maxLength = 50) => {
    if (url.length <= maxLength) return url;
    return url.substring(0, maxLength) + '...';
  };

  if (loading) {
    return (
      <div className="card text-center">
        <LoadingSpinner size="lg" />
        <h3 className="text-lg font-medium text-gray-900 mt-4">Loading Quiz History</h3>
        <p className="text-gray-600 mt-2">Fetching your past quizzes...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="card">
        <div className="flex items-center space-x-3 text-red-600 mb-4">
          <AlertCircle className="h-5 w-5" />
          <h3 className="text-lg font-medium">Error Loading Quizzes</h3>
        </div>
        <p className="text-gray-600 mb-4">{error}</p>
        <button
          onClick={loadQuizzes}
          className="btn-primary flex items-center space-x-2"
        >
          <RefreshCw className="h-4 w-4" />
          <span>Try Again</span>
        </button>
      </div>
    );
  }

  if (quizzes.length === 0) {
    return (
      <div className="card text-center">
        <BookOpen className="h-12 w-12 text-gray-400 mx-auto mb-4" />
        <h3 className="text-lg font-medium text-gray-900 mb-2">No Quizzes Yet</h3>
        <p className="text-gray-600 mb-4">
          You haven't generated any quizzes yet. Go to the "Generate Quiz" tab to create your first quiz!
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Quiz History</h2>
          <p className="text-gray-600 mt-1">
            {quizzes.length} quiz{quizzes.length !== 1 ? 'es' : ''} generated
          </p>
        </div>
        <button
          onClick={loadQuizzes}
          className="btn-secondary flex items-center space-x-2"
          disabled={loading}
        >
          <RefreshCw className={`h-4 w-4 ${loading ? 'animate-spin' : ''}`} />
          <span>Refresh</span>
        </button>
      </div>

      {/* Quiz Table */}
      <div className="card overflow-hidden">
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Article
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  URL
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Questions
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Created
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Actions
                </th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {quizzes.map((quiz) => (
                <tr key={quiz.id} className="hover:bg-gray-50">
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="text-sm font-medium text-gray-900">
                      {quiz.title}
                    </div>
                    <div className="text-sm text-gray-500">ID: {quiz.id}</div>
                  </td>
                  <td className="px-6 py-4">
                    <a
                      href={quiz.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center space-x-1 text-primary-600 hover:text-primary-700 text-sm"
                      title={quiz.url}
                    >
                      <span>{truncateUrl(quiz.url)}</span>
                      <ExternalLink className="h-3 w-3" />
                    </a>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                      {quiz.question_count} questions
                    </span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="flex items-center space-x-1 text-sm text-gray-500">
                      <Calendar className="h-3 w-3" />
                      <span>{formatDate(quiz.created_at)}</span>
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <button
                      onClick={() => handleViewQuiz(quiz.id)}
                      className="inline-flex items-center space-x-1 text-primary-600 hover:text-primary-700 text-sm font-medium"
                    >
                      <Eye className="h-4 w-4" />
                      <span>View Details</span>
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Quiz Details Modal */}
      {showModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg max-w-6xl w-full max-h-[90vh] overflow-hidden flex flex-col">
            {/* Modal Header */}
            <div className="flex items-center justify-between p-6 border-b">
              <h3 className="text-lg font-medium text-gray-900">Quiz Details</h3>
              <button
                onClick={handleCloseModal}
                className="text-gray-400 hover:text-gray-600 transition-colors"
              >
                <X className="h-6 w-6" />
              </button>
            </div>

            {/* Modal Content */}
            <div className="flex-1 overflow-y-auto p-6">
              {modalLoading ? (
                <div className="text-center py-12">
                  <LoadingSpinner size="lg" />
                  <p className="text-gray-600 mt-4">Loading quiz details...</p>
                </div>
              ) : selectedQuiz ? (
                <QuizDisplay quiz={selectedQuiz} />
              ) : (
                <div className="text-center py-12">
                  <AlertCircle className="h-12 w-12 text-red-400 mx-auto mb-4" />
                  <p className="text-gray-600">Failed to load quiz details</p>
                </div>
              )}
            </div>

            {/* Modal Footer */}
            <div className="border-t p-6">
              <div className="flex justify-end">
                <button
                  onClick={handleCloseModal}
                  className="btn-secondary"
                >
                  Close
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default PastQuizzes;