'use client';

import { useState, useEffect, useCallback } from 'react';
import { useRouter } from 'next/navigation';
import { ROUTES, API_URL, API_ENDPOINTS } from '@/constants';
import { Activity } from '@/types';
import { getAuthHeaders } from '@/utils/auth';

// Extended activity type with result data
export interface ActivityWithResults extends Activity {
  latestResult?: {
    id: number;
    status: string;
    total_steps?: number;
    success_steps?: number;
    partial_steps?: number;
    failed_steps?: number;
    completed_steps?: number;
  };
  stepCounts?: {
    success: number;
    partial: number;
    failed: number;
    pending: number;
  };
}

export interface PaginationState {
  page: number;
  limit: number;
  total: number;
  totalPages: number;
}

export function useActivitiesList(initialLimit = 10) {
  const router = useRouter();
  const [searchTerm, setSearchTerm] = useState('');
  const [activities, setActivities] = useState<ActivityWithResults[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [pagination, setPagination] = useState<PaginationState>({
    page: 1,
    limit: initialLimit,
    total: 0,
    totalPages: 0,
  });

  // Fetch activities and their results from API
  const fetchActivities = useCallback(async (page: number, limit: number) => {
    try {
      setIsLoading(true);
      const skip = (page - 1) * limit;

      const response = await fetch(
        `${API_URL}${API_ENDPOINTS.ACTIVITIES.LIST}?skip=${skip}&limit=${limit}`,
        { headers: getAuthHeaders() }
      );

      if (!response.ok) {
        throw new Error('Erro ao carregar atividades');
      }

      const data = await response.json();

      // API returns {total: number, activities: array}
      const activitiesArray: Activity[] = Array.isArray(data)
        ? data
        : (data.activities && Array.isArray(data.activities) ? data.activities : []);

      const total = data.total || activitiesArray.length;

      // Fetch results for each activity to get step counts
      const activitiesWithResults: ActivityWithResults[] = await Promise.all(
        activitiesArray.map(async (activity) => {
          try {
            const resultsResponse = await fetch(
              `${API_URL}/api/results/activity/${activity.id}`,
              { headers: getAuthHeaders() }
            );

            if (resultsResponse.ok) {
              const results = await resultsResponse.json();
              if (results && results.length > 0) {
                // Get the most recent result (first since results are ordered by id desc)
                const latestResult = results[0];

                // Calculate step counts from result
                const stepCounts = {
                  success: latestResult.success_steps || 0,
                  partial: latestResult.partial_steps || 0,
                  failed: latestResult.failed_steps || 0,
                  pending: Math.max(0, (latestResult.total_steps || 0) -
                    (latestResult.success_steps || 0) -
                    (latestResult.partial_steps || 0) -
                    (latestResult.failed_steps || 0)),
                };

                return {
                  ...activity,
                  latestResult,
                  stepCounts,
                };
              }
            }
          } catch (resultErr) {
            console.log(`No results for activity ${activity.id}`);
          }

          // No results - count from activity steps (all pending)
          const totalSteps = activity.steps?.length || 0;
          return {
            ...activity,
            stepCounts: {
              success: 0,
              partial: 0,
              failed: 0,
              pending: totalSteps,
            },
          };
        })
      );

      setActivities(activitiesWithResults);
      setPagination({
        page,
        limit,
        total,
        totalPages: Math.ceil(total / limit),
      });
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido');
      console.error('Error fetching activities:', err);
      setActivities([]);
    } finally {
      setIsLoading(false);
    }
  }, []);

  // Initial fetch
  useEffect(() => {
    fetchActivities(pagination.page, pagination.limit);
  }, []);

  // Handle page change
  const goToPage = useCallback((newPage: number) => {
    if (newPage >= 1 && newPage <= pagination.totalPages) {
      fetchActivities(newPage, pagination.limit);
    }
  }, [fetchActivities, pagination.totalPages, pagination.limit]);

  // Handle limit change
  const setPageLimit = useCallback((newLimit: number) => {
    fetchActivities(1, newLimit);
  }, [fetchActivities]);

  // Filter activities by search term (client-side for current page)
  const filteredActivities = Array.isArray(activities)
    ? activities.filter((activity) =>
        activity.type.toLowerCase().includes(searchTerm.toLowerCase()) ||
        activity.patient?.username?.toLowerCase().includes(searchTerm.toLowerCase()) ||
        activity.therapist?.username?.toLowerCase().includes(searchTerm.toLowerCase())
      )
    : [];

  const handleDelete = async (activityId: number) => {
    if (!confirm('Tem certeza que deseja excluir esta atividade?')) {
      return;
    }

    try {
      const response = await fetch(`${API_URL}${API_ENDPOINTS.ACTIVITIES.DELETE(activityId)}`, {
        method: 'DELETE',
        headers: getAuthHeaders(),
      });

      if (!response.ok) {
        throw new Error('Erro ao excluir atividade');
      }

      // Refresh the current page
      fetchActivities(pagination.page, pagination.limit);
    } catch (err) {
      alert(err instanceof Error ? err.message : 'Erro ao excluir atividade');
    }
  };

  const handleRowClick = (activityId: number) => {
    router.push(ROUTES.ACTIVITY_RESULT(activityId));
  };

  const handleRun = (activityId: number) => {
    router.push(ROUTES.ACTIVITY_WAITING(activityId));
  };

  return {
    searchTerm,
    setSearchTerm,
    filteredActivities,
    totalActivities: pagination.total,
    isLoading,
    error,
    handleDelete,
    handleRowClick,
    handleRun,
    pagination,
    goToPage,
    setPageLimit,
    refresh: () => fetchActivities(pagination.page, pagination.limit),
  };
}
