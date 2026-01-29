import { Patient } from './patient';
import { User } from './user';

export type StrengthLevel = 'weak' | 'moderate' | 'strong';
export type ActivityStatus = 'pending' | 'in_progress' | 'completed' | 'cancelled';
export type ResultStatus = 'success' | 'partial' | 'failed' | 'pending';
export type GripType = 'pinch' | 'power' | 'lateral' | 'palmar' | 'tripod' | 'pulp';

export interface Activity {
  id: number;
  patient_id: number;
  therapist_id: number;
  type: string;
  status: ActivityStatus;
  grip: GripType;
  date: string;
  created_at: string;
  patient: Patient;
  therapist: User;
  source_code?: string;
  javascript_code?: string;
  steps?: ActivityStep[];
}

export interface ActivityCreate {
  name: string;
  patient_id: number;
  steps: ActivityStep[];
}

export interface ActivityUpdate {
  name: string;
  patient_id: number;
  steps: ActivityStep[];
}

export interface ActivityList {
  total: number;
  activities: Activity[];
}

export type StepType = 'grip' | 'hold' | 'release' | 'free_movement';

export type ActivityStep =
  | {
      id: string;
      type: 'grip';
      gripType: GripType;
      description: string;
      completed: boolean;
      status: ResultStatus;
    }
  | {
      id: string;
      type: 'hold';
      duration: number;
      description: string;
      completed: boolean;
      status: ResultStatus;
    }
  | {
      id: string;
      type: 'release';
      description: string;
      completed: boolean;
      status: ResultStatus;
    }
  | {
      id: string;
      type: 'free_movement';
      description: string;
      completed: boolean;
      status: ResultStatus;
    };

export interface ActivityResultData {
  id: number;
  name: string;
  status: ActivityStatus;
  patientName: string;
  therapistName: string;
  createdAt: string;
  completedAt: string | null;
  sourceCode: string;
  steps: ActivityStep[];
  summary: {
    totalSteps: number;
    completedSteps: number;
    successSteps: number;
    partialSteps: number;
    failedSteps: number;
    pendingSteps: number;
    averageStrength: StrengthLevel;
    totalDuration: number;
  };
}
