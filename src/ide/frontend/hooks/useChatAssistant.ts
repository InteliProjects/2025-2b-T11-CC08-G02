'use client';

import { useState } from 'react';
import { ChatMessage, ChatRequest, ChatResponse, Patient, MentionSuggestion } from '@/types';
import { API_URL, API_ENDPOINTS } from '@/constants';
import { getAuthHeaders } from '@/utils/auth';

export function useChatAssistant() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [sessionId, setSessionId] = useState<number | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [suggestedActions, setSuggestedActions] = useState<string[]>([]);
  const [activityDraft, setActivityDraft] = useState<any | null>(null);

  const sendMessage = async (
    message: string,
    mentionedPatients?: number[]
  ): Promise<boolean> => {
    setIsLoading(true);
    setError(null);

    // Add user message immediately to local state
    const userMessage: ChatMessage = {
      id: Date.now(),
      session_id: sessionId || 0,
      role: 'user',
      content: message,
      created_at: new Date().toISOString(),
      metadata: mentionedPatients ? { mentioned_patients: mentionedPatients } : undefined,
    };

    setMessages(prev => [...prev, userMessage]);

    try {
      const request: ChatRequest = {
        message,
        session_id: sessionId || undefined,
        mentioned_patients: mentionedPatients,
      };

      const response = await fetch(`${API_URL}${API_ENDPOINTS.CHAT.SEND_MESSAGE}`, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: JSON.stringify(request),
      });

      if (!response.ok) {
        throw new Error('Erro ao enviar mensagem');
      }

      const data: ChatResponse = await response.json();

      // Update session ID if this is a new session
      if (!sessionId) {
        setSessionId(data.session_id);
      }

      // Add assistant message to local state
      setMessages(prev => [...prev, data.message]);
      setSuggestedActions(data.suggested_actions || []);

      // Check if there's an activity draft in the response
      if (data.message.metadata?.activity_draft) {
        setActivityDraft(data.message.metadata.activity_draft);
      }
      
      // Note: Removed auto-redirect - now handled by "Visualizar Atividade" button

      setIsLoading(false);
      return true;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido');
      setIsLoading(false);
      return false;
    }
  };

  const generateActivity = async (modifications?: string, createInDb: boolean = false) => {
    if (!sessionId) {
      setError('Nenhuma sessão de chat ativa');
      return null;
    }

    setIsLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_URL}${API_ENDPOINTS.CHAT.GENERATE_ACTIVITY}`, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: JSON.stringify({
          session_id: sessionId,
          modifications,
          create_in_db: createInDb,
        }),
      });

      if (!response.ok) {
        throw new Error('Erro ao gerar atividade');
      }

      const data = await response.json();
      setIsLoading(false);
      return data;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido');
      setIsLoading(false);
      return null;
    }
  };

  const loadSession = async (id: number) => {
    setIsLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_URL}${API_ENDPOINTS.CHAT.SESSIONS}/${id}`, {
        headers: getAuthHeaders(),
      });

      if (!response.ok) {
        throw new Error('Erro ao carregar sessão');
      }

      const data = await response.json();
      setSessionId(data.id);
      setMessages(data.messages || []);
      setIsLoading(false);
      return true;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido');
      setIsLoading(false);
      return false;
    }
  };

  const resetChat = () => {
    setMessages([]);
    setSessionId(null);
    setError(null);
    setSuggestedActions([]);
    setActivityDraft(null);
  };

  const loadSessions = async () => {
    try {
      const response = await fetch(`${API_URL}${API_ENDPOINTS.CHAT.SESSIONS}`, {
        headers: getAuthHeaders(),
      });

      if (!response.ok) {
        throw new Error('Erro ao carregar sessões');
      }

      const data = await response.json();
      return data.sessions || [];
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido');
      return [];
    }
  };

  const deleteSession = async (id: number) => {
    try {
      const response = await fetch(`${API_URL}${API_ENDPOINTS.CHAT.SESSIONS}/${id}`, {
        method: 'DELETE',
        headers: getAuthHeaders(),
      });

      if (!response.ok) {
        throw new Error('Erro ao excluir sessão');
      }

      // If deleted session is the current one, reset chat
      if (sessionId === id) {
        resetChat();
      }

      return true;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido');
      return false;
    }
  };

  return {
    messages,
    sessionId,
    isLoading,
    error,
    suggestedActions,
    activityDraft,
    sendMessage,
    generateActivity,
    loadSession,
    loadSessions,
    deleteSession,
    resetChat,
  };
}

export function usePatientMentions(patients: Patient[]) {
  const [query, setQuery] = useState('');
  const [suggestions, setSuggestions] = useState<MentionSuggestion[]>([]);
  const [showSuggestions, setShowSuggestions] = useState(false);

  const filterPatients = (searchQuery: string) => {
    // If search is empty or just @, show all patients
    const filtered = patients
      .filter(patient =>
        !searchQuery || patient.username.toLowerCase().includes(searchQuery.toLowerCase())
      )
      .map(patient => ({
        id: patient.id,
        username: patient.username,
        display: `@${patient.username}`,
      }))
      .slice(0, 10); // Show up to 10 suggestions

    setSuggestions(filtered);
    setShowSuggestions(filtered.length > 0);
  };

  const handleInputChange = (text: string) => {
    setQuery(text);

    // Check for @ mentions
    const lastAtSymbol = text.lastIndexOf('@');
    
    if (lastAtSymbol !== -1) {
      const textAfterAt = text.slice(lastAtSymbol + 1);
      const spaceAfterAt = textAfterAt.indexOf(' ');
      
      if (spaceAfterAt === -1) {
        // Still typing the mention
        filterPatients(textAfterAt);
      } else {
        setShowSuggestions(false);
      }
    } else {
      setShowSuggestions(false);
      setSuggestions([]);
    }
  };

  const selectSuggestion = (suggestion: MentionSuggestion, currentText: string) => {
    const lastAtSymbol = currentText.lastIndexOf('@');
    const textBeforeAt = currentText.slice(0, lastAtSymbol);
    // Show patient name in input for better UX
    const newText = `${textBeforeAt}@${suggestion.username} `;
    
    setQuery(newText);
    setShowSuggestions(false);
    setSuggestions([]);
    
    return newText;
  };

  const extractMentionedPatients = (text: string): number[] => {
    // Extract patient IDs by matching @username with actual patient names
    const mentionRegex = /@(\w+(?:\s+\w+)*)/g;
    const matches = [...text.matchAll(mentionRegex)];
    
    return matches
      .map(match => {
        const username = match[1].trim();
        const patient = patients.find(p => 
          p.username.toLowerCase() === username.toLowerCase()
        );
        return patient?.id;
      })
      .filter((id): id is number => id !== undefined);
  };

  // Convert @PatientName to @123 for backend
  const convertMentionsToIds = (text: string): string => {
    let converted = text;
    patients.forEach(patient => {
      // Match @PatientName (case insensitive, handles multi-word names)
      const regex = new RegExp(`@${patient.username.replace(/\s+/g, '\\s+')}\\b`, 'gi');
      converted = converted.replace(regex, `@${patient.id}`);
    });
    return converted;
  };

  // Format message for display: replace @123 with @PatientName
  const formatMessageForDisplay = (text: string): string => {
    let formatted = text;
    patients.forEach(patient => {
      const regex = new RegExp(`@${patient.id}\\b`, 'g');
      formatted = formatted.replace(regex, `@${patient.username}`);
    });
    return formatted;
  };

  return {
    query,
    suggestions,
    showSuggestions,
    handleInputChange,
    selectSuggestion,
    extractMentionedPatients,
    convertMentionsToIds,
    formatMessageForDisplay,
    setQuery,
  };
}
