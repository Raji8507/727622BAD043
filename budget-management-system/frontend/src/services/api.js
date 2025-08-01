import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle token expiration
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Authentication API
export const authAPI = {
  login: (credentials) => api.post('/login', credentials),
  getProfile: () => api.get('/profile'),
};

// Budget requests API
export const requestsAPI = {
  createRequest: (data) => api.post('/requests', data),
  getRequests: () => api.get('/requests'),
  getPendingRequests: () => api.get('/requests/pending'),
  approveRequest: (id) => api.patch(`/requests/${id}/approve`),
  rejectRequest: (id, reason) => api.patch(`/requests/${id}/reject`, { reason }),
  getDashboardStats: () => api.get('/dashboard/stats'),
};

// Users API (Admin only)
export const usersAPI = {
  getUsers: () => api.get('/users'),
  createUser: (data) => api.post('/users', data),
  updateUser: (id, data) => api.put(`/users/${id}`, data),
  deleteUser: (id) => api.delete(`/users/${id}`),
  getDepartments: () => api.get('/departments'),
};

export default api;