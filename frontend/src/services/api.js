/**
 * API service for communicating with the Wiki Quiz backend
 */

import axios from 'axios';

// Create axios instance with base configuration
const api = axios.create({
  baseURL: '/api', // Proxied to backend through Vite
  timeout: 60000, // 60 seconds timeout for quiz generation
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for logging
api.interceptors.request.use(
  (config) => {
    console.log(`API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('API Request Error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => {
    console.log(`API Response: ${response.status} ${response.config.url}`);
    return response;
  },
  (error) => {
    console.error('API Response Error:', error.response?.data || error.message);
    
    // Handle specific error cases
    if (error.response?.status === 400) {
      throw new Error(error.response.data.detail || 'Invalid request');
    } else if (error.response?.status === 404) {
      throw new Error('Resource not found');
    } else if (error.response?.status >= 500) {
      throw new Error('Server error. Please try again later.');
    } else if (error.code === 'ECONNABORTED') {
      throw new Error('Request timeout. The operation took too long.');
    }
    
    throw new Error(error.response?.data?.detail || 'An unexpected error occurred');
  }
);

/**
 * Generate a quiz from a Wikipedia URL
 * @param {string} url - Wikipedia article URL
 * @returns {Promise<Object>} Quiz data
 */
export const generateQuiz = async (url) => {
  try {
    const response = await api.post('/generate-quiz', { url });
    return response.data;
  } catch (error) {
    throw error;
  }
};

/**
 * Get all past quizzes
 * @returns {Promise<Array>} List of quiz summaries
 */
export const getPastQuizzes = async () => {
  try {
    const response = await api.get('/quizzes');
    return response.data;
  } catch (error) {
    throw error;
  }
};

/**
 * Get a specific quiz by ID
 * @param {number} quizId - Quiz ID
 * @returns {Promise<Object>} Complete quiz data
 */
export const getQuizById = async (quizId) => {
  try {
    const response = await api.get(`/quiz/${quizId}`);
    return response.data;
  } catch (error) {
    throw error;
  }
};

export default api;