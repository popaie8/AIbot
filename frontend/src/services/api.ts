import axios from 'axios';
import type {
  AccountValue,
  Position,
  Trade,
  LeaderboardModel,
  AccountSummary,
  ApiResponse
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiService = {
  // Account endpoints
  getAccountValueHistory: async (days: number = 30): Promise<AccountValue[]> => {
    const response = await api.get<ApiResponse<AccountValue[]>>(`/api/account/value?days=${days}`);
    return response.data.data;
  },

  getAccountSummary: async (): Promise<AccountSummary> => {
    const response = await api.get<ApiResponse<AccountSummary>>('/api/account/summary');
    return response.data.data;
  },

  // Position endpoints
  getPositions: async (): Promise<Position[]> => {
    const response = await api.get<ApiResponse<Position[]>>('/api/positions');
    return response.data.data;
  },

  // Trade endpoints
  getTrades: async (limit?: number): Promise<Trade[]> => {
    const url = limit ? `/api/trades?limit=${limit}` : '/api/trades';
    const response = await api.get<ApiResponse<Trade[]>>(url);
    return response.data.data;
  },

  // Leaderboard endpoint
  getLeaderboard: async (): Promise<LeaderboardModel[]> => {
    const response = await api.get<ApiResponse<LeaderboardModel[]>>('/api/leaderboard');
    return response.data.data;
  },

  // Health check
  healthCheck: async (): Promise<{ status: string; timestamp: string }> => {
    const response = await api.get('/api/health');
    return response.data;
  },
};

export default apiService;
