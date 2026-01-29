import { useQuery } from '@tanstack/react-query';
import apiClient from '@/services/api';

interface DashboardStats {
  totalPatients: number;
  totalActivities: number;
  totalSessions: number;
  averageSuccessRate: number;
}

interface RecentResult {
  id: string;
  patient: string;
  activity: string;
  date: string;
  score: number;
}

interface SessionTimelineData {
  date: string;
  sessions: number;
}

interface TopActivityData {
  name: string;
  executions: number;
}

export function useDashboardStats() {
  return useQuery<DashboardStats>({
    queryKey: ['dashboard', 'stats'],
    queryFn: async () => {
      const response = await apiClient.get('/api/dashboard/stats');
      return response.data;
    },
  });
}

export function useRecentResults(limit: number = 5) {
  return useQuery<RecentResult[]>({
    queryKey: ['dashboard', 'recent-results', limit],
    queryFn: async () => {
      const response = await apiClient.get(`/api/dashboard/recent-results?limit=${limit}`);
      return response.data;
    },
  });
}

export function useSessionsTimeline(days: number = 30) {
  return useQuery<SessionTimelineData[]>({
    queryKey: ['dashboard', 'sessions-timeline', days],
    queryFn: async () => {
      const response = await apiClient.get(`/api/dashboard/sessions-timeline?days=${days}`);
      return response.data;
    },
  });
}

export function useTopActivities(limit: number = 5) {
  return useQuery<TopActivityData[]>({
    queryKey: ['dashboard', 'top-activities', limit],
    queryFn: async () => {
      const response = await apiClient.get(`/api/dashboard/top-activities?limit=${limit}`);
      return response.data;
    },
  });
}


