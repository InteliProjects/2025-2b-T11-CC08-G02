'use client';

import { useState, useRef, useCallback, useEffect, useMemo } from 'react';
import { SensorReading } from './useSensorData';
import api from '@/services/api';

// Generate unique ID for steps using crypto.randomUUID or fallback
const generateUniqueStepId = (): string => {
  if (typeof crypto !== 'undefined' && crypto.randomUUID) {
    return `step-${crypto.randomUUID()}`;
  }
  // Fallback for older browsers
  return `step-${Date.now()}-${Math.random().toString(36).substring(2, 11)}`;
};

// Types for step execution
export type StepType = 'grip' | 'hold' | 'release' | 'free_movement';
export type StepStatus = 'pending' | 'in_progress' | 'completed' | 'partial' | 'failed';
export type GripType = 'pinch' | 'power' | 'lateral' | 'palmar' | 'tripod' | 'pulp';

// Free movement duration constant (3 seconds)
const FREE_MOVEMENT_DURATION = 3000;

export interface ExecutionStep {
  id: string;
  index: number;
  type: StepType;
  status: StepStatus;
  description: string;
  // Grip-specific
  gripType?: GripType;
  // Hold-specific
  targetDuration?: number;
  actualDuration?: number;
  remainingTime?: number;
  // Validation data
  forceThreshold: number;
  forceAchieved?: number;
  maxForce?: number;
  avgForce?: number;
  sensorData?: SensorReading;
  // Timestamps
  startedAt?: Date;
  completedAt?: Date;
}

export interface ExecutionState {
  status: 'idle' | 'running' | 'paused' | 'completed' | 'failed';
  currentStepIndex: number;
  steps: ExecutionStep[];
  startTime?: Date;
  endTime?: Date;
  totalDuration: number;
  isPaused: boolean;
  pausedAt?: Date;
  pauseAccumulatedTime: number; // Time spent paused
}

export interface StepExecutionResult {
  activityId: number;
  status: 'success' | 'partial' | 'failed';
  strength: 'weak' | 'moderate' | 'strong';
  totalSteps: number;
  completedSteps: number;
  successSteps: number;
  partialSteps: number;
  failedSteps: number;
  totalDurationSeconds: number;
  avgForce: number;
  maxForce: number;
  stepResults: StepResult[];
}

export interface StepResult {
  stepIndex: number;
  stepType: StepType;
  status: StepStatus;
  gripType?: GripType;
  targetDuration?: number;
  actualDuration?: number;
  sensorData?: SensorReading;
  maxForce?: number;
  avgForce?: number;
  forceThreshold?: number;
  forceAchieved?: number;
  startedAt?: Date;
  completedAt?: Date;
}

// Grip validation thresholds per grip type
const GRIP_THRESHOLDS: Record<GripType, { min: number; strong: number }> = {
  pinch: { min: 200, strong: 500 },
  power: { min: 400, strong: 800 },
  lateral: { min: 250, strong: 550 },
  palmar: { min: 350, strong: 700 },
  tripod: { min: 200, strong: 450 },
  pulp: { min: 150, strong: 400 },
};

// Which fingers are primarily used for each grip type
const GRIP_FINGERS: Record<GripType, (keyof SensorReading)[]> = {
  pinch: ['thumb', 'index'],
  power: ['thumb', 'index', 'middle', 'ring', 'pinky'],
  lateral: ['thumb', 'index'],
  palmar: ['thumb', 'middle', 'ring', 'pinky'],
  tripod: ['thumb', 'index', 'middle'],
  pulp: ['thumb', 'index'],
};

interface UseStepExecutionOptions {
  activityId: number;
  steps: any[]; // Steps from the activity
  onComplete?: (result: StepExecutionResult) => void;
  onStepComplete?: (step: ExecutionStep, index: number) => void;
}

export function useStepExecution(options: UseStepExecutionOptions) {
  const { activityId, steps: rawSteps, onComplete, onStepComplete } = options;

  // Ref to track if steps have been initialized
  const initializedRef = useRef(false);
  const rawStepsJsonRef = useRef<string>('');

  // Initialize execution steps from raw activity steps - only called once or on reset
  const createSteps = (steps: any[]): ExecutionStep[] => {
    if (!steps || steps.length === 0) return [];

    return steps.map((step, index) => {
      const baseStep: ExecutionStep = {
        id: generateUniqueStepId(),
        index,
        type: step.type as StepType,
        status: 'pending',
        description: step.description || getDefaultDescription(step),
        forceThreshold: getForceThreshold(step),
      };

      if (step.type === 'grip' && step.gripType) {
        baseStep.gripType = step.gripType as GripType;
      }

      if (step.type === 'hold' && step.duration) {
        baseStep.targetDuration = step.duration;
        baseStep.remainingTime = step.duration;
      }

      if (step.type === 'free_movement') {
        baseStep.targetDuration = FREE_MOVEMENT_DURATION / 1000;
        baseStep.remainingTime = FREE_MOVEMENT_DURATION / 1000;
      }

      return baseStep;
    });
  };

  // State - initialize with empty, will be populated by useEffect
  const [execution, setExecution] = useState<ExecutionState>({
    status: 'idle',
    currentStepIndex: 0,
    steps: [],
    totalDuration: 0,
    isPaused: false,
    pauseAccumulatedTime: 0,
  });

  // Initialize steps only once when rawSteps are available
  useEffect(() => {
    const currentJson = JSON.stringify(rawSteps);

    // Only initialize if rawSteps changed and we haven't started execution
    if (rawSteps && rawSteps.length > 0 && currentJson !== rawStepsJsonRef.current) {
      if (execution.status === 'idle' || !initializedRef.current) {
        rawStepsJsonRef.current = currentJson;
        initializedRef.current = true;
        setExecution(prev => ({
          ...prev,
          steps: createSteps(rawSteps),
        }));
      }
    }
  }, [rawSteps, execution.status]);

  // Refs for sensor data and timers
  const sensorRef = useRef<SensorReading | null>(null);
  const forceSamplesRef = useRef<number[]>([]);
  const holdTimerRef = useRef<NodeJS.Timeout | null>(null);
  const holdStartRef = useRef<number>(0);
  const holdElapsedRef = useRef<number>(0);

  // Release step refs - for detecting consistent low force
  const releaseLowForceCountRef = useRef<number>(0);
  const releaseStartTimeRef = useRef<number>(0);
  const releaseTimerRef = useRef<NodeJS.Timeout | null>(null);

  // Ref to prevent multiple completeStep calls for the same step (race condition protection)
  const completingStepRef = useRef<number | null>(null);

  // Free movement refs
  const freeMovementStartRef = useRef<number>(0);

  // Release detection constants
  const RELEASE_NOISE_THRESHOLD = 80; // Force below this is considered noise/interference
  const RELEASE_LOW_FORCE_THRESHOLD = 120; // Force below this is considered "releasing"
  const RELEASE_CONSECUTIVE_READINGS = 8; // Number of consecutive low readings to confirm release
  const RELEASE_TIMEOUT_MS = 3000; // Max time to wait for release (fallback)

  // Update sensor value from external source
  const updateSensorValue = useCallback((reading: SensorReading) => {
    sensorRef.current = reading;
  }, []);

  // Get force threshold based on step
  function getForceThreshold(step: any): number {
    if (step.type === 'grip' && step.gripType) {
      return GRIP_THRESHOLDS[step.gripType as GripType]?.min || 200;
    }
    if (step.type === 'hold') {
      return 150; // Lower threshold for maintaining hold
    }
    if (step.type === 'free_movement') {
      return 0; // No threshold for free movement - just record data
    }
    return 100; // Release threshold
  }

  // Get default description based on step type
  function getDefaultDescription(step: any): string {
    switch (step.type) {
      case 'grip':
        return `Realize a preensao tipo ${step.gripType || 'padrao'}`;
      case 'hold':
        return `Mantenha a preensao por ${step.duration || 5} segundos`;
      case 'release':
        return 'Solte o objeto suavemente';
      case 'free_movement':
        return step.description || 'Execute o movimento livre indicado pelo terapeuta';
      default:
        return 'Execute o passo';
    }
  }

  // Calculate force for validation based on grip type
  const calculateGripForce = useCallback((reading: SensorReading, gripType?: GripType): number => {
    if (!reading) return 0;

    const fingers = gripType ? GRIP_FINGERS[gripType] : ['thumb', 'index', 'middle', 'ring', 'pinky'];
    const forces = fingers.map(f => reading[f] || 0);

    // Return average of relevant fingers
    return forces.reduce((sum, f) => sum + f, 0) / forces.length;
  }, []);

  // Validate a grip step
  const validateGripStep = useCallback((step: ExecutionStep, reading: SensorReading): StepStatus => {
    const force = calculateGripForce(reading, step.gripType);
    const threshold = step.forceThreshold;
    const strongThreshold = step.gripType ? GRIP_THRESHOLDS[step.gripType].strong : threshold * 2;

    if (force >= strongThreshold) return 'completed';
    if (force >= threshold) return 'partial';
    return 'pending';
  }, [calculateGripForce]);

  // Validate a release step - returns force level category
  const validateReleaseStep = useCallback((reading: SensorReading): { status: StepStatus; maxForce: number; isLowForce: boolean; isNoise: boolean } => {
    const maxForce = Math.max(
      reading.thumb || 0,
      reading.index || 0,
      reading.middle || 0,
      reading.ring || 0,
      reading.pinky || 0
    );

    // Categorize the force level
    const isNoise = maxForce <= RELEASE_NOISE_THRESHOLD;
    const isLowForce = maxForce <= RELEASE_LOW_FORCE_THRESHOLD;

    // Immediate release if force is at noise level (essentially zero)
    if (isNoise) {
      return { status: 'completed', maxForce, isLowForce: true, isNoise: true };
    }

    // Low force but not noise - might be releasing or interference
    if (isLowForce) {
      return { status: 'pending', maxForce, isLowForce: true, isNoise: false };
    }

    // Force still high - not released
    return { status: 'pending', maxForce, isLowForce: false, isNoise: false };
  }, []);

  // Start execution
  const start = useCallback(() => {
    // Reset race condition protection
    completingStepRef.current = null;

    setExecution(prev => ({
      ...prev,
      status: 'running',
      currentStepIndex: 0,
      startTime: new Date(),
      isPaused: false,
      steps: prev.steps.map((s, i) => ({
        ...s,
        status: i === 0 ? 'in_progress' : 'pending',
        startedAt: i === 0 ? new Date() : undefined,
      })),
    }));
    forceSamplesRef.current = [];
  }, []);

  // Pause execution
  const pause = useCallback(() => {
    if (execution.status !== 'running') return;

    // If in a hold step, save elapsed time
    if (holdTimerRef.current) {
      clearInterval(holdTimerRef.current);
      holdTimerRef.current = null;
      holdElapsedRef.current = Date.now() - holdStartRef.current;
    }

    setExecution(prev => ({
      ...prev,
      status: 'paused',
      isPaused: true,
      pausedAt: new Date(),
    }));
  }, [execution.status]);

  // Resume execution
  const resume = useCallback(() => {
    if (execution.status !== 'paused') return;

    const pauseDuration = execution.pausedAt
      ? Date.now() - execution.pausedAt.getTime()
      : 0;

    setExecution(prev => ({
      ...prev,
      status: 'running',
      isPaused: false,
      pausedAt: undefined,
      pauseAccumulatedTime: prev.pauseAccumulatedTime + pauseDuration,
    }));

    // Resume hold timer if we were in a hold step
    const currentStep = execution.steps[execution.currentStepIndex];
    if (currentStep?.type === 'hold' && holdElapsedRef.current > 0) {
      startHoldTimer(currentStep, holdElapsedRef.current);
    }
  }, [execution.status, execution.pausedAt, execution.steps, execution.currentStepIndex]);

  // Stop execution
  const stop = useCallback(() => {
    if (holdTimerRef.current) {
      clearInterval(holdTimerRef.current);
      holdTimerRef.current = null;
    }

    if (releaseTimerRef.current) {
      clearTimeout(releaseTimerRef.current);
      releaseTimerRef.current = null;
    }

    // Reset release tracking
    releaseStartTimeRef.current = 0;
    releaseLowForceCountRef.current = 0;

    setExecution(prev => ({
      ...prev,
      status: 'completed',
      endTime: new Date(),
    }));
  }, []);

  // Move to next step
  const nextStep = useCallback(() => {
    const nextIndex = execution.currentStepIndex + 1;

    // Reset race condition protection for the next step
    completingStepRef.current = null;

    // Reset release tracking for next step
    if (releaseTimerRef.current) {
      clearTimeout(releaseTimerRef.current);
      releaseTimerRef.current = null;
    }
    releaseStartTimeRef.current = 0;
    releaseLowForceCountRef.current = 0;

    // Reset free movement tracking
    freeMovementStartRef.current = 0;

    if (nextIndex >= execution.steps.length) {
      // All steps completed
      stop();
      return;
    }

    setExecution(prev => ({
      ...prev,
      currentStepIndex: nextIndex,
      steps: prev.steps.map((s, i) => ({
        ...s,
        status: i === nextIndex ? 'in_progress' : s.status,
        startedAt: i === nextIndex ? new Date() : s.startedAt,
      })),
    }));

    forceSamplesRef.current = [];
    holdElapsedRef.current = 0;
  }, [execution.currentStepIndex, execution.steps.length, stop]);

  // Complete current step
  const completeStep = useCallback((status: StepStatus, force?: number) => {
    const currentIndex = execution.currentStepIndex;
    const currentStep = execution.steps[currentIndex];
    if (!currentStep) return;

    // Prevent multiple completeStep calls for the same step (race condition protection)
    if (completingStepRef.current === currentIndex) {
      console.log('⚠️ completeStep already in progress for step', currentIndex);
      return;
    }
    completingStepRef.current = currentIndex;

    const avgForce = forceSamplesRef.current.length > 0
      ? forceSamplesRef.current.reduce((a, b) => a + b, 0) / forceSamplesRef.current.length
      : force || 0;

    const maxForce = forceSamplesRef.current.length > 0
      ? Math.max(...forceSamplesRef.current)
      : force || 0;

    const updatedStep: ExecutionStep = {
      ...currentStep,
      status,
      completedAt: new Date(),
      forceAchieved: force,
      avgForce,
      maxForce,
      sensorData: sensorRef.current || undefined,
      actualDuration: currentStep.type === 'hold' ? holdElapsedRef.current / 1000 : undefined,
    };

    setExecution(prev => ({
      ...prev,
      steps: prev.steps.map((s, i) =>
        i === prev.currentStepIndex ? updatedStep : s
      ),
    }));

    onStepComplete?.(updatedStep, execution.currentStepIndex);

    // Clear hold timer if exists
    if (holdTimerRef.current) {
      clearInterval(holdTimerRef.current);
      holdTimerRef.current = null;
    }

    // Move to next step after a short delay
    setTimeout(nextStep, 500);
  }, [execution.steps, execution.currentStepIndex, nextStep, onStepComplete]);

  // Start hold timer
  const startHoldTimer = useCallback((step: ExecutionStep, startFrom: number = 0) => {
    if (holdTimerRef.current) {
      clearInterval(holdTimerRef.current);
    }

    const targetDuration = (step.targetDuration || 5) * 1000;
    holdStartRef.current = Date.now() - startFrom;

    holdTimerRef.current = setInterval(() => {
      const elapsed = Date.now() - holdStartRef.current;
      const remaining = Math.max(0, targetDuration - elapsed);

      setExecution(prev => ({
        ...prev,
        steps: prev.steps.map((s, i) =>
          i === prev.currentStepIndex
            ? { ...s, remainingTime: Math.ceil(remaining / 1000), actualDuration: elapsed / 1000 }
            : s
        ),
      }));

      // Check if hold is complete
      if (remaining <= 0) {
        holdElapsedRef.current = targetDuration;

        // Validate final force
        const reading = sensorRef.current;
        if (reading) {
          const currentStep = execution.steps[execution.currentStepIndex];
          const force = calculateGripForce(reading, currentStep?.gripType);
          const status: StepStatus = force >= (step.forceThreshold || 150) ? 'completed' : 'partial';
          completeStep(status, force);
        } else {
          completeStep('completed');
        }
      }
    }, 100);
  }, [execution.steps, execution.currentStepIndex, calculateGripForce, completeStep]);

  // Process sensor reading for validation
  const processSensorReading = useCallback((reading: SensorReading) => {
    if (execution.status !== 'running' || execution.isPaused) return;

    const currentStep = execution.steps[execution.currentStepIndex];
    if (!currentStep || currentStep.status !== 'in_progress') return;

    // Record force sample
    const force = calculateGripForce(reading, currentStep.gripType);
    forceSamplesRef.current.push(force);

    switch (currentStep.type) {
      case 'grip': {
        const status = validateGripStep(currentStep, reading);
        if (status === 'completed' || status === 'partial') {
          // Give user feedback and wait for them to maintain briefly
          if (forceSamplesRef.current.length >= 5) { // At least 0.5s of samples
            completeStep(status, force);
          }
        }
        break;
      }

      case 'hold': {
        // Start hold timer if not started
        if (!holdTimerRef.current) {
          startHoldTimer(currentStep);
        }

        // Check if force dropped below threshold during hold
        if (force < (currentStep.forceThreshold || 150)) {
          // Mark as failed if force dropped significantly
          if (holdElapsedRef.current > 1000) { // Only fail if we had at least 1s of hold
            completeStep('partial', force);
          }
        }
        break;
      }

      case 'release': {
        const releaseResult = validateReleaseStep(reading);

        // Initialize release tracking on first reading
        if (releaseStartTimeRef.current === 0) {
          releaseStartTimeRef.current = Date.now();
          releaseLowForceCountRef.current = 0;

          // Set up timeout fallback
          if (releaseTimerRef.current) {
            clearTimeout(releaseTimerRef.current);
          }
          releaseTimerRef.current = setTimeout(() => {
            // Timeout reached - complete with whatever status we have
            const avgForce = forceSamplesRef.current.length > 0
              ? forceSamplesRef.current.reduce((a, b) => a + b, 0) / forceSamplesRef.current.length
              : 0;

            // If average force during release period was low, consider it successful
            if (avgForce <= RELEASE_LOW_FORCE_THRESHOLD) {
              completeStep('completed', avgForce);
            } else {
              // Force was still somewhat high, but time is up - partial success
              completeStep('partial', avgForce);
            }

            // Reset release tracking
            releaseStartTimeRef.current = 0;
            releaseLowForceCountRef.current = 0;
          }, RELEASE_TIMEOUT_MS);
        }

        // Check for immediate completion (noise level = essentially zero)
        if (releaseResult.isNoise) {
          releaseLowForceCountRef.current++;

          // If we have enough consecutive noise-level readings, complete immediately
          if (releaseLowForceCountRef.current >= 3) {
            if (releaseTimerRef.current) {
              clearTimeout(releaseTimerRef.current);
              releaseTimerRef.current = null;
            }
            completeStep('completed', releaseResult.maxForce);
            releaseStartTimeRef.current = 0;
            releaseLowForceCountRef.current = 0;
          }
        }
        // Check for low force (possible release with interference)
        else if (releaseResult.isLowForce) {
          releaseLowForceCountRef.current++;

          // If we have enough consecutive low-force readings, consider released
          if (releaseLowForceCountRef.current >= RELEASE_CONSECUTIVE_READINGS) {
            if (releaseTimerRef.current) {
              clearTimeout(releaseTimerRef.current);
              releaseTimerRef.current = null;
            }
            completeStep('completed', releaseResult.maxForce);
            releaseStartTimeRef.current = 0;
            releaseLowForceCountRef.current = 0;
          }
        }
        // Force is still high - reset counter
        else {
          releaseLowForceCountRef.current = 0;
        }
        break;
      }

      case 'free_movement': {
        // Initialize timer on first reading
        if (freeMovementStartRef.current === 0) {
          freeMovementStartRef.current = Date.now();
        }

        // Calculate elapsed time
        const elapsed = Date.now() - freeMovementStartRef.current;
        const remaining = Math.max(0, FREE_MOVEMENT_DURATION - elapsed);

        // Update remaining time in the step
        setExecution(prev => ({
          ...prev,
          steps: prev.steps.map((s, i) =>
            i === prev.currentStepIndex
              ? { ...s, remainingTime: Math.ceil(remaining / 1000), targetDuration: FREE_MOVEMENT_DURATION / 1000 }
              : s
          ),
        }));

        // Complete after duration - always success (just recording data)
        if (remaining <= 0) {
          const avgForce = forceSamplesRef.current.length > 0
            ? forceSamplesRef.current.reduce((a, b) => a + b, 0) / forceSamplesRef.current.length
            : force;
          completeStep('completed', avgForce);
          freeMovementStartRef.current = 0;
        }
        break;
      }
    }
  }, [
    execution.status,
    execution.isPaused,
    execution.steps,
    execution.currentStepIndex,
    calculateGripForce,
    validateGripStep,
    validateReleaseStep,
    completeStep,
    startHoldTimer,
  ]);

  // Generate result summary
  const generateResult = useCallback((): StepExecutionResult => {
    const { steps, startTime, endTime, pauseAccumulatedTime } = execution;

    const completedSteps = steps.filter(s => s.status === 'completed').length;
    const partialSteps = steps.filter(s => s.status === 'partial').length;
    const failedSteps = steps.filter(s => s.status === 'failed').length;
    const successSteps = completedSteps;

    const allForces = steps
      .filter(s => s.avgForce !== undefined)
      .map(s => s.avgForce!);
    const allMaxForces = steps
      .filter(s => s.maxForce !== undefined)
      .map(s => s.maxForce!);

    const avgForce = allForces.length > 0
      ? allForces.reduce((a, b) => a + b, 0) / allForces.length
      : 0;
    const maxForce = allMaxForces.length > 0
      ? Math.max(...allMaxForces)
      : 0;

    const totalDuration = startTime && endTime
      ? (endTime.getTime() - startTime.getTime() - pauseAccumulatedTime) / 1000
      : 0;

    // Determine overall status
    let status: 'success' | 'partial' | 'failed';
    if (failedSteps === 0 && partialSteps === 0) {
      status = 'success';
    } else if (completedSteps > 0 || partialSteps > 0) {
      status = 'partial';
    } else {
      status = 'failed';
    }

    // Determine strength level
    let strength: 'weak' | 'moderate' | 'strong';
    if (avgForce >= 500) {
      strength = 'strong';
    } else if (avgForce >= 250) {
      strength = 'moderate';
    } else {
      strength = 'weak';
    }

    return {
      activityId,
      status,
      strength,
      totalSteps: steps.length,
      completedSteps,
      successSteps,
      partialSteps,
      failedSteps,
      totalDurationSeconds: totalDuration,
      avgForce,
      maxForce,
      stepResults: steps.map(s => ({
        stepIndex: s.index,
        stepType: s.type,
        status: s.status === 'in_progress' ? 'pending' : s.status,
        gripType: s.gripType,
        targetDuration: s.targetDuration,
        actualDuration: s.actualDuration,
        sensorData: s.sensorData,
        maxForce: s.maxForce,
        avgForce: s.avgForce,
        forceThreshold: s.forceThreshold,
        forceAchieved: s.forceAchieved,
        startedAt: s.startedAt,
        completedAt: s.completedAt,
      })),
    };
  }, [activityId, execution]);

  // Save result to backend
  const saveResult = useCallback(async (): Promise<void> => {
    const result = generateResult();

    try {
      await api.post('/api/results/with-steps', {
        activity_id: result.activityId,
        status: result.status,
        strength: result.strength,
        total_steps: result.totalSteps,
        completed_steps: result.completedSteps,
        success_steps: result.successSteps,
        partial_steps: result.partialSteps,
        failed_steps: result.failedSteps,
        total_duration_seconds: result.totalDurationSeconds,
        avg_force: result.avgForce,
        max_force: result.maxForce,
        step_results: result.stepResults.map(sr => ({
          step_index: sr.stepIndex,
          step_type: sr.stepType,
          status: sr.status,
          grip_type: sr.gripType,
          target_duration: sr.targetDuration,
          actual_duration: sr.actualDuration,
          sensor_data: sr.sensorData,
          max_force: sr.maxForce,
          avg_force: sr.avgForce,
          force_threshold: sr.forceThreshold,
          force_achieved: sr.forceAchieved,
          started_at: sr.startedAt?.toISOString(),
          completed_at: sr.completedAt?.toISOString(),
        })),
      });

      onComplete?.(result);
    } catch (error) {
      console.error('Error saving result:', error);
      throw error;
    }
  }, [generateResult, onComplete]);

  // Reset execution
  const reset = useCallback(() => {
    if (holdTimerRef.current) {
      clearInterval(holdTimerRef.current);
      holdTimerRef.current = null;
    }

    if (releaseTimerRef.current) {
      clearTimeout(releaseTimerRef.current);
      releaseTimerRef.current = null;
    }

    // Reset release tracking
    releaseStartTimeRef.current = 0;
    releaseLowForceCountRef.current = 0;

    // Reset free movement tracking
    freeMovementStartRef.current = 0;

    // Reset race condition protection
    completingStepRef.current = null;

    setExecution({
      status: 'idle',
      currentStepIndex: 0,
      steps: initializeSteps(),
      totalDuration: 0,
      isPaused: false,
      pauseAccumulatedTime: 0,
    });

    forceSamplesRef.current = [];
    holdElapsedRef.current = 0;

    // Reset initialization flag and recreate steps
    initializedRef.current = false;
    rawStepsJsonRef.current = '';
  }, [rawSteps]);

  // Cleanup on unmount
  useEffect(() => {
    return () => {
      if (holdTimerRef.current) {
        clearInterval(holdTimerRef.current);
      }
      if (releaseTimerRef.current) {
        clearTimeout(releaseTimerRef.current);
      }
    };
  }, []);

  // Call onComplete when execution finishes
  useEffect(() => {
    if (execution.status === 'completed') {
      const result = generateResult();
      onComplete?.(result);
    }
  }, [execution.status, generateResult, onComplete]);

  return {
    // State
    execution,
    currentStep: execution.steps[execution.currentStepIndex] || null,
    isRunning: execution.status === 'running',
    isPaused: execution.status === 'paused',
    isCompleted: execution.status === 'completed',
    progress: execution.steps.length > 0
      ? (execution.steps.filter(s => s.status !== 'pending' && s.status !== 'in_progress').length / execution.steps.length) * 100
      : 0,

    // Actions
    start,
    pause,
    resume,
    stop,
    reset,
    updateSensorValue,
    processSensorReading,
    saveResult,
    generateResult,
  };
}
