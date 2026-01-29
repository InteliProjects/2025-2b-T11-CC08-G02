export const getBaseUrl = () => {
  if (process.env.NEXT_PUBLIC_API_URL) {
    return process.env.NEXT_PUBLIC_API_URL;
  }
  if (typeof window !== 'undefined') {
    // Detect GitHub Codespaces environment
    if (window.location.hostname.includes('github.dev') || window.location.hostname.includes('gitpod.io')) {
      // Replace the frontend port (usually 3000) with the backend port (8000)
      // This assumes the standard Codespaces URL format: name-3000.app.github.dev
      return window.location.origin.replace('-3000', '-8000');
    }
  }
  return 'http://localhost:8000';
};

export const API_URL = getBaseUrl();

export const API_ENDPOINTS = {
  USERS: {
    BASE: '/api/users',
  },
  PATIENTS: {
    BASE: '/api/patients',
  },
  ACTIVITIES: {
    BASE: '/api/activities',
    LIST: '/api/activities/',
    GET: (id: number) => `/api/activities/${id}`,
    DELETE: (id: number) => `/api/activities/${id}`,
    BY_PATIENT: (id: number) => `/api/activities/patient/${id}`,
    BY_THERAPIST: (id: number) => `/api/activities/therapist/${id}`,
    BY_STATUS: (status: string) => `/api/activities/status/${status}`,
  },
  RESULTS: {
    BASE: '/api/results',
    BY_ACTIVITY: (id: number) => `/api/results/activity/${id}`,
  },
  CHAT: {
    BASE: '/api/chat',
    SESSIONS: '/api/chat/sessions',
    SEND_MESSAGE: '/api/chat/chat',
    GENERATE_ACTIVITY: '/api/chat/generate-activity',
    SESSION_MESSAGES: (sessionId: number) => `/api/chat/sessions/${sessionId}/messages`,
  },
} as const;
