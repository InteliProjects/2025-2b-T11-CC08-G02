export interface ChatMessage {
  id: number;
  session_id: number;
  role: 'user' | 'assistant' | 'system';
  content: string;
  metadata?: {
    mentioned_patients?: number[];
    patient_context?: any;
    activity_draft?: any;
    activity_id?: number;
    activity_name?: string;
    patient_id?: number;
    show_button?: boolean;
    multiple_activities?: boolean;
    activities?: Array<{
      activity_id: number;
      patient_id: number;
      patient_name: string;
    }>;
  };
  created_at: string;
}

export interface ChatSession {
  id: number;
  therapist_id: number;
  patient_id?: number;
  title: string;
  status: 'active' | 'completed' | 'cancelled';
  activity_created: boolean;
  activity_id?: number;
  created_at: string;
  updated_at: string;
  messages: ChatMessage[];
}

export interface ChatRequest {
  message: string;
  session_id?: number;
  mentioned_patients?: number[];
}

export interface ChatResponse {
  session_id: number;
  message: ChatMessage;
  suggested_actions?: string[];
  activity_id?: number;
}

export interface ActivityGenerationRequest {
  session_id: number;
  modifications?: string;
  create_in_db?: boolean;
}

export interface ActivityGenerationResponse {
  activity_name: string;
  patient_id: number;
  steps: any[];
  generated_code: string;
  activity_id?: number;
  message: string;
}

export interface MentionSuggestion {
  id: number;
  username: string;
  display: string;
}
