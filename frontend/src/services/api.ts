import axios, { AxiosError } from 'axios';
import type { FlightSearchRequest, FlightSearchResponse, FlightOffer, HealthCheckResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface ApiError {
  error: string;
  detail?: string;
}

// Error handler
const handleApiError = (error: unknown): never => {
  if (axios.isAxiosError(error)) {
    const axiosError = error as AxiosError<ApiError>;
    const message = axiosError.response?.data?.detail || axiosError.message || 'An error occurred';
    throw new Error(message);
  }
  throw error;
};

// API methods
export const flightApi = {
  searchFlights: async (searchRequest: FlightSearchRequest): Promise<FlightSearchResponse> => {
    try {
      const response = await api.post<FlightSearchResponse>('/api/flights/search', searchRequest);
      return response.data;
    } catch (error) {
      handleApiError(error);
    }
  },

  getSearchResults: async (searchId: number, limit?: number): Promise<FlightOffer[]> => {
    try {
      const params = limit ? { limit } : {};
      const response = await api.get<FlightOffer[]>(`/api/flights/search/${searchId}`, { params });
      return response.data;
    } catch (error) {
      handleApiError(error);
    }
  },

  getCheapestFlights: async (
    origin: string,
    destination: string,
    limit: number = 10,
    days: number = 30
  ): Promise<FlightOffer[]> => {
    try {
      const response = await api.get<FlightOffer[]>('/api/flights/cheapest', {
        params: { origin, destination, limit, days },
      });
      return response.data;
    } catch (error) {
      handleApiError(error);
    }
  },

  healthCheck: async (): Promise<HealthCheckResponse> => {
    try {
      const response = await api.get<HealthCheckResponse>('/health');
      return response.data;
    } catch (error) {
      handleApiError(error);
    }
  },
};

export default api;
