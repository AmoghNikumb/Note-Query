import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 300000, // 5 minutes for OCR/Ingestion
});

export const apiService = {
  uploadPDF: async (file, onUploadProgress) => {
    const formData = new FormData();
    formData.append('file', file);

    const config = {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      onUploadProgress,
    };

    try {
      const response = await apiClient.post('/api/upload', formData, config);
      return response.data;
    } catch (error) {
      throw error.response?.data || { error: 'Failed to upload PDF' };
    }
  },

  getSummary: async (documentId) => {
    try {
      const response = await apiClient.get(`/api/summary?document_id=${documentId}`);
      return response.data;
    } catch (error) {
      throw error.response?.data || { error: 'Failed to get summary' };
    }
  },

  askQuestion: async (question, documentId) => {
    try {
      const response = await apiClient.post('/api/ask', {
        question,
        document_id: documentId,
      });
      return response.data;
    } catch (error) {
      throw error.response?.data || { error: 'Failed to get answer' };
    }
  },
};
