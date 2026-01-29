'use client';

import { useState, useEffect, useCallback } from 'react';
import { ActivityResultData, ResultStatus, StrengthLevel } from '@/types';
import api from '@/services/api';

const GRIP_TYPE_LABELS: Record<string, string> = {
  pinch: 'Pinca',
  power: 'Forca',
  lateral: 'Lateral',
  palmar: 'Palmar',
  tripod: 'Tripod',
  pulp: 'Polpa',
};

const getStepDescription = (step: any): string => {
  const stepType = step.type || step.step_type;

  if (stepType === 'grip') {
    const gripType = step.gripType || step.grip_type;
    const gripLabel = GRIP_TYPE_LABELS[gripType] || gripType || 'Padrao';
    return `Agarre com ${gripLabel}`;
  }
  if (stepType === 'hold') {
    const duration = step.duration || step.target_duration || 5;
    return `Mantenha por ${duration} segundos`;
  }
  if (stepType === 'free_movement') {
    return step.description || 'Movimento Livre';
  }
  if (stepType === 'release') {
    return 'Solte a preensao';
  }
  return 'Passo desconhecido';
};

const mockActivityData: ActivityResultData = {
  id: 1,
  name: 'Carregando...',
  status: 'pending',
  patientName: '',
  therapistName: '',
  createdAt: '',
  completedAt: null,
  sourceCode: '',
  steps: [],
  summary: {
    totalSteps: 0,
    completedSteps: 0,
    successSteps: 0,
    partialSteps: 0,
    failedSteps: 0,
    pendingSteps: 0,
    averageStrength: 'moderate',
    totalDuration: 0,
  },
};

export function useActivityResult(activityId: number) {
  const [selectedStep, setSelectedStep] = useState<string | null>(null);
  const [activityData, setActivityData] = useState<ActivityResultData>(mockActivityData);
  const [loading, setLoading] = useState(true);
  const [latestResult, setLatestResult] = useState<any>(null);

  const fetchActivity = useCallback(async () => {
    try {
      setLoading(true);

      // Fetch activity data
      const activityResponse = await api.get(`/api/activities/${activityId}`);
      const activity = activityResponse.data;

      // Fetch results for this activity
      let resultWithSteps = null;
      try {
        const resultsResponse = await api.get(`/api/results/activity/${activityId}`);
        const results = resultsResponse.data;

        if (results && results.length > 0) {
          // Get the most recent result
          const latestResultId = results[results.length - 1].id;

          // Fetch the result with step details
          const resultWithStepsResponse = await api.get(`/api/results/${latestResultId}/with-steps`);
          resultWithSteps = resultWithStepsResponse.data;
          setLatestResult(resultWithSteps);
        }
      } catch (resultError) {
        console.log('No results found for activity:', resultError);
      }

      // Map steps - prioritize step_results from the result if available
      let steps: any[] = [];

      if (resultWithSteps && resultWithSteps.step_results && resultWithSteps.step_results.length > 0) {
        // Use step results from the execution
        steps = resultWithSteps.step_results.map((stepResult: any, index: number) => ({
          id: String(stepResult.id || index + 1),
          type: stepResult.step_type,
          gripType: stepResult.grip_type,
          duration: stepResult.target_duration,
          actualDuration: stepResult.actual_duration,
          description: getStepDescription(stepResult),
          completed: stepResult.status === 'completed',
          status: stepResult.status === 'completed' ? 'success' : stepResult.status,
          avgForce: stepResult.avg_force,
          maxForce: stepResult.max_force,
          forceThreshold: stepResult.force_threshold,
          forceAchieved: stepResult.force_achieved,
        }));
      } else if (activity.steps && activity.steps.length > 0) {
        // Fallback to activity definition steps (all pending)
        steps = activity.steps.map((step: any, index: number) => ({
          id: String(index + 1),
          type: step.type,
          gripType: step.gripType,
          duration: step.duration,
          description: getStepDescription(step),
          completed: false,
          status: 'pending' as ResultStatus,
        }));
      }

      // Calculate summary from actual results or steps
      const totalSteps = steps.length;
      const successSteps = steps.filter((s) => s.status === 'success' || s.status === 'completed').length;
      const partialSteps = steps.filter((s) => s.status === 'partial').length;
      const failedSteps = steps.filter((s) => s.status === 'failed').length;
      const pendingSteps = steps.filter((s) => s.status === 'pending').length;
      const completedSteps = successSteps + partialSteps;

      // Get total duration from result or calculate from steps
      const totalDuration = resultWithSteps?.total_duration_seconds
        ? Math.round(resultWithSteps.total_duration_seconds)
        : steps.filter((s) => s.type === 'hold').reduce((sum, s) => sum + (s.duration || 0), 0);

      // Determine average strength from result
      let averageStrength: StrengthLevel = 'moderate';
      if (resultWithSteps?.strength) {
        averageStrength = resultWithSteps.strength as StrengthLevel;
      } else if (resultWithSteps?.avg_force) {
        if (resultWithSteps.avg_force >= 500) averageStrength = 'strong';
        else if (resultWithSteps.avg_force >= 250) averageStrength = 'moderate';
        else averageStrength = 'weak';
      }

      const summary = {
        totalSteps,
        completedSteps,
        successSteps,
        partialSteps,
        failedSteps,
        pendingSteps,
        averageStrength,
        totalDuration,
      };

      const transformedData: ActivityResultData = {
        id: activity.id,
        name: `Atividade ${activity.type}`,
        status: resultWithSteps?.status || activity.status,
        patientName: activity.patient?.username || 'Desconhecido',
        therapistName: activity.therapist?.username || 'Desconhecido',
        createdAt: activity.created_at,
        completedAt: resultWithSteps?.created_at || activity.date,
        sourceCode: activity.source_code || '',
        steps,
        summary,
      };

      setActivityData(transformedData);
    } catch (error) {
      console.error('Error fetching activity:', error);
    } finally {
      setLoading(false);
    }
  }, [activityId]);

  useEffect(() => {
    if (activityId) {
      fetchActivity();
    }
  }, [activityId, fetchActivity]);

  const hasResults = activityData.steps.some((s) => s.status !== 'pending');

  const statusChartData = [
    { label: 'Sucesso', value: activityData.summary.successSteps, color: '#16a34a' },
    { label: 'Parcial', value: activityData.summary.partialSteps, color: '#ca8a04' },
    { label: 'Falhou', value: activityData.summary.failedSteps, color: '#dc2626' },
  ];

  // Use actual force data from steps, not mock data
  const strengthChartData = activityData.steps.map((step, index) => ({
    time: `P${index + 1}`,
    value: Math.round(step.avgForce || step.maxForce || 0),
  }));

  const getStatusLabel = (status: ResultStatus): string => {
    switch (status) {
      case 'success':
        return 'Sucesso';
      case 'completed':
        return 'Sucesso';
      case 'partial':
        return 'Parcial';
      case 'failed':
        return 'Falhou';
      case 'pending':
        return 'Pendente';
      default:
        return 'Desconhecido';
    }
  };

  const getStrengthLabel = (strength: StrengthLevel): string => {
    switch (strength) {
      case 'weak':
        return 'Fraco';
      case 'moderate':
        return 'Moderado';
      case 'strong':
        return 'Forte';
      default:
        return 'Desconhecido';
    }
  };

  return {
    activityData,
    selectedStep,
    setSelectedStep,
    statusChartData,
    strengthChartData,
    getStatusLabel,
    getStrengthLabel,
    refreshActivity: fetchActivity,
    hasResults,
    loading,
    latestResult,
  };
}
