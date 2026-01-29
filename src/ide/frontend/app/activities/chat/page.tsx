'use client';

import { useState, useEffect, useRef } from 'react';
import { useRouter } from 'next/navigation';
import { useChatAssistant, usePatientMentions, usePatientsData } from '@/hooks';
import { Button } from '@/components/ui/button';
import { Send, MessageSquare, User, Bot, ArrowLeft, Check, Loader2, Plus, Clock, Menu, X, Trash2 } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

interface ChatSession {
  id: number;
  title: string;
  updated_at: string;
  patient_id?: number;
}

export default function ChatAssistantPage() {
  const router = useRouter();
  const {
    messages,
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
    sessionId,
  } = useChatAssistant();

  // Buscar pacientes da API
  const { patients, isLoading: loadingPatients, error: patientsError } = usePatientsData();

  const {
    query,
    suggestions,
    showSuggestions,
    handleInputChange,
    selectSuggestion,
    extractMentionedPatients,
    convertMentionsToIds,
    formatMessageForDisplay,
    setQuery,
  } = usePatientMentions(patients);

  const [inputValue, setInputValue] = useState('');
  const [sessions, setSessions] = useState<ChatSession[]>([]);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [isCreatingActivity, setIsCreatingActivity] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLTextAreaElement>(null);

  // Load sessions on mount
  useEffect(() => {
    const fetchSessions = async () => {
      const loadedSessions = await loadSessions();
      setSessions(loadedSessions);
    };
    fetchSessions();
  }, []);

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Focus input on mount
  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  const handleSend = async () => {
    if (!inputValue.trim() || isLoading || isCreatingActivity) return;

    // Convert @PatientName to @123 before sending to backend
    const messageWithIds = convertMentionsToIds(inputValue);
    const mentionedPatients = extractMentionedPatients(inputValue);
    
    // Clear input immediately
    const messageCopy = inputValue;
    setInputValue('');
    setQuery('');
    
    const success = await sendMessage(messageWithIds, mentionedPatients);

    if (success) {
      // Reload sessions to update the list
      const loadedSessions = await loadSessions();
      setSessions(loadedSessions);
    } else {
      // Restore message if failed
      setInputValue(messageCopy);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const handleInputChangeLocal = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
    const value = e.target.value;
    setInputValue(value);
    handleInputChange(value);
  };

  const handleSuggestionClick = (suggestion: any) => {
    const newText = selectSuggestion(suggestion, inputValue);
    setInputValue(newText);
    inputRef.current?.focus();
  };

  const handleCreateActivity = async () => {
    if (isCreatingActivity || !activityDraft) return;
    
    console.log('handleCreateActivity called - creating activity in DB');
    setIsCreatingActivity(true);
    
    try {
      // Call generateActivity with createInDb=true to save to database
      // Backend will save a success message with activity_id in metadata
      const result = await generateActivity(undefined, true);
      
      console.log('generateActivity result:', result);
      
      if (result && result.activity_id) {
        console.log('Activity created with ID:', result.activity_id);
        
        // Reload session to get backend's success message
        if (sessionId) {
          await loadSession(sessionId);
        }
      } else {
        console.error('Failed to generate/create activity');
      }
    } catch (error) {
      console.error('Error in handleCreateActivity:', error);
    } finally {
      setIsCreatingActivity(false);
    }
  };

  const handleLoadSession = async (id: number) => {
    await loadSession(id);
  };

  const handleDeleteSession = async (id: number, e: React.MouseEvent) => {
    e.stopPropagation(); // Prevent triggering loadSession
    
    if (!confirm('Tem certeza que deseja excluir esta conversa?')) {
      return;
    }

    const success = await deleteSession(id);
    if (success) {
      // Reload sessions list
      const loadedSessions = await loadSessions();
      setSessions(loadedSessions);
    }
  };

  const handleNewChat = () => {
    resetChat();
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffInHours = (now.getTime() - date.getTime()) / (1000 * 60 * 60);

    if (diffInHours < 1) {
      return 'Agora';
    } else if (diffInHours < 24) {
      return `${Math.floor(diffInHours)}h atrás`;
    } else if (diffInHours < 48) {
      return 'Ontem';
    } else {
      return date.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit' });
    }
  };

  return (
    <div className="flex h-[calc(100vh-4rem)] bg-gray-50">
      {/* Sidebar - Reduced width */}
      <div
        className={`${
          sidebarOpen ? 'w-64' : 'w-0'
        } border-r border-gray-200 bg-white transition-all duration-300 overflow-hidden`}
      >
        <div className="flex h-full flex-col">
          {/* Sidebar Header */}
          <div className="border-b border-gray-200 p-4">
            <div className="flex items-center justify-between mb-3">
              <h2 className="text-sm font-semibold text-gray-900">Conversas</h2>
              <Button
                variant="ghost"
                size="sm"
                onClick={() => setSidebarOpen(false)}
                className="lg:hidden"
              >
                <X className="h-4 w-4" />
              </Button>
            </div>
            <Button
              onClick={handleNewChat}
              className="w-full gap-2 bg-gray-900 hover:bg-gray-800"
              size="sm"
            >
              <Plus className="h-4 w-4" />
              Nova Conversa
            </Button>
          </div>

          {/* Sessions List */}
          <div className="flex-1 overflow-y-auto p-2">
            {sessions.length === 0 ? (
              <div className="flex flex-col items-center justify-center py-8 text-center px-4">
                <MessageSquare className="h-8 w-8 text-gray-300 mb-2" />
                <p className="text-xs text-gray-500">Nenhuma conversa ainda</p>
              </div>
            ) : (
              <div className="space-y-1">
                {sessions.map((session) => (
                  <div
                    key={session.id}
                    className={`w-full rounded-lg p-3 transition-colors group cursor-pointer ${
                      sessionId === session.id
                        ? 'bg-gray-100'
                        : 'hover:bg-gray-50'
                    }`}
                    onClick={() => handleLoadSession(session.id)}
                  >
                    <div className="flex items-start justify-between gap-2">
                      <div className="flex-1 min-w-0">
                        <p className="text-sm font-medium text-gray-900 truncate">
                          {session.title}
                        </p>
                        <div className="flex items-center gap-1 mt-1">
                          <Clock className="h-3 w-3 text-gray-400" />
                          <span className="text-xs text-gray-500">
                            {formatDate(session.updated_at)}
                          </span>
                        </div>
                      </div>
                      <button
                        onClick={(e) => handleDeleteSession(session.id, e)}
                        className="opacity-0 group-hover:opacity-100 transition-opacity p-1 hover:bg-red-100 rounded"
                        title="Excluir conversa"
                      >
                        <Trash2 className="h-4 w-4 text-red-600" />
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="flex flex-1 flex-col">
        {/* Header */}
        <div className="border-b border-gray-200 bg-white px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              {!sidebarOpen && (
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={() => setSidebarOpen(true)}
                >
                  <Menu className="h-4 w-4" />
                </Button>
              )}
              <Button
                variant="ghost"
                size="sm"
                onClick={() => router.push('/activities')}
                className="gap-2"
              >
                <ArrowLeft className="h-4 w-4" />
                Voltar
              </Button>
              <div className="flex items-center gap-2">
                <MessageSquare className="h-5 w-5 text-gray-900" />
                <h1 className="text-xl font-semibold text-gray-900">
                  Assistente de Criação de Atividades
                </h1>
              </div>
            </div>
            
            {activityDraft && (
              <Button
                onClick={handleCreateActivity}
                disabled={isCreatingActivity}
                className="gap-2 bg-gray-900 hover:bg-gray-800"
              >
                {isCreatingActivity ? (
                  <>
                    <Loader2 className="h-4 w-4 animate-spin" />
                    Criando...
                  </>
                ) : (
                  <>
                    <Check className="h-4 w-4" />
                    Criar Atividade
                  </>
                )}
              </Button>
            )}
          </div>
        </div>

        {/* Messages Area */}
        <div className="flex-1 overflow-y-auto px-6 py-6">
          <div className="mx-auto max-w-4xl space-y-4">
            {messages.length === 0 && (
              <div className="flex flex-col items-center justify-center py-12 text-center">
                <div className="mb-4 rounded-full bg-gray-100 p-4">
                  <MessageSquare className="h-8 w-8 text-gray-900" />
                </div>
                <h2 className="mb-2 text-xl font-semibold text-gray-900">
                  Bem-vindo ao Assistente de Atividades
                </h2>
                <p className="max-w-md text-sm text-gray-600">
                  Descreva a atividade que deseja criar e eu vou ajudá-lo a montar os passos necessários.
                  Você pode mencionar pacientes usando @.
                </p>
              </div>
            )}

            {messages.map((message, index) => (
              <div
                key={message.id || index}
                className={`flex gap-3 ${
                  message.role === 'user' ? 'justify-end' : 'justify-start'
                }`}
              >
                {message.role === 'assistant' && (
                  <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-gray-100">
                    <Bot className="h-5 w-5 text-gray-900" />
                  </div>
                )}
                
                <div
                  className={`max-w-[80%] rounded-lg px-4 py-3 ${
                    message.role === 'user'
                      ? 'bg-gray-900 text-white'
                      : 'bg-white text-gray-900 shadow-sm border border-gray-200'
                  }`}
                >
                  <div className="prose prose-sm max-w-none">
                    <ReactMarkdown
                      remarkPlugins={[remarkGfm]}
                      components={{
                        p: ({ children }) => <p className="whitespace-pre-wrap text-sm mb-2 last:mb-0">{children}</p>,
                        strong: ({ children }) => <strong className="font-semibold">{children}</strong>,
                        em: ({ children }) => <em className="italic">{children}</em>,
                        h1: ({ children }) => <h1 className="text-lg font-bold mb-2">{children}</h1>,
                        h2: ({ children }) => <h2 className="text-base font-bold mb-2">{children}</h2>,
                        h3: ({ children }) => <h3 className="text-sm font-bold mb-1">{children}</h3>,
                        ul: ({ children }) => <ul className="list-disc list-inside mb-2 space-y-0.5">{children}</ul>,
                        ol: ({ children }) => <ol className="list-decimal list-inside mb-2 space-y-0.5">{children}</ol>,
                        li: ({ children, ...props }) => <li className="text-sm" {...props}>{children}</li>,
                        code: ({ inline, children, ...props }: any) =>
                          inline ? (
                            <code className="rounded bg-gray-100 px-1 py-0.5 text-xs font-mono" {...props}>
                              {children}
                            </code>
                          ) : (
                            <code className="block rounded bg-gray-100 p-2 text-xs font-mono overflow-x-auto" {...props}>
                              {children}
                            </code>
                          ),
                      }}
                    >
                      {formatMessageForDisplay(message.content)}
                    </ReactMarkdown>
                  </div>
                  
                  {message.metadata?.activity_draft && (
                    <div className="mt-3 rounded border-t border-gray-200 pt-3">
                      <p className="text-xs font-semibold text-gray-700 mb-2">
                        Atividade Proposta:
                      </p>
                      <p className="text-xs text-gray-600">
                        {message.metadata.activity_draft.activity_name}
                      </p>
                      <p className="text-xs text-gray-500 mt-1">
                        {message.metadata.activity_draft.steps?.length || 0} passos
                      </p>
                    </div>
                  )}
                  
                  {/* Multiple activities - render a button for each */}
                  {message.metadata?.multiple_activities && message.metadata?.activities && (
                    <div className="mt-3 pt-3 border-t border-gray-200 space-y-2">
                      {message.metadata.activities.map((activity: any, idx: number) => (
                        <Button
                          key={activity.activity_id}
                          onClick={() => router.push(`/activities/${activity.activity_id}/result`)}
                          className="w-full bg-gray-900 hover:bg-gray-800 text-white text-sm justify-between"
                          size="sm"
                        >
                          <span>{activity.patient_name}</span>
                          <span className="text-xs opacity-70">Ver Atividade</span>
                        </Button>
                      ))}
                    </div>
                  )}
                  
                  {/* Single activity - simple button (only if show_button is true) */}
                  {message.metadata?.show_button && message.metadata?.activity_id && !message.metadata?.multiple_activities && (
                    <div className="mt-3 pt-3 border-t border-gray-200">
                      <Button
                        onClick={() => router.push(`/activities/${message.metadata?.activity_id}/result`)}
                        className="w-full bg-gray-900 hover:bg-gray-800 text-white text-sm"
                        size="sm"
                      >
                        Visualizar Atividade
                      </Button>
                    </div>
                  )}
                </div>
                
                {message.role === 'user' && (
                  <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-gray-200">
                    <User className="h-5 w-5 text-gray-600" />
                  </div>
                )}
              </div>
            ))}

            {isLoading && (
              <div className="flex gap-3">
                <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-gray-100">
                  <Bot className="h-5 w-5 text-gray-900" />
                </div>
                <div className="rounded-lg bg-white px-4 py-3 shadow-sm border border-gray-200">
                  <div className="flex gap-1">
                    <div className="h-2 w-2 animate-bounce rounded-full bg-gray-900 [animation-delay:-0.3s]"></div>
                    <div className="h-2 w-2 animate-bounce rounded-full bg-gray-900 [animation-delay:-0.15s]"></div>
                    <div className="h-2 w-2 animate-bounce rounded-full bg-gray-900"></div>
                  </div>
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>
        </div>

        {/* Input Area */}
        <div className="border-t border-gray-200 bg-white px-6 py-4">
          <div className="mx-auto max-w-4xl">
            {error && (
              <div className="mb-3 rounded-lg bg-red-50 px-4 py-2 text-sm text-red-600">
                {error}
              </div>
            )}

            <div className="relative">
              <div className="flex gap-2">
                <div className="relative flex-1">
                  <textarea
                    ref={inputRef}
                    value={inputValue}
                    onChange={handleInputChangeLocal}
                    onKeyDown={handleKeyDown}
                    placeholder="Digite sua mensagem... (use @ para mencionar pacientes)"
                    className="w-full resize-none rounded-lg border border-gray-300 px-4 py-3 text-sm focus:border-gray-900 focus:outline-none focus:ring-1 focus:ring-gray-900 disabled:bg-gray-50 disabled:cursor-not-allowed"
                    rows={3}
                    disabled={isLoading || isCreatingActivity}
                  />
                  
                  {/* Patient Mentions Autocomplete */}
                  {showSuggestions && suggestions.length > 0 && (
                    <div className="absolute bottom-full left-0 mb-2 w-full rounded-lg border border-gray-200 bg-white shadow-lg z-10 max-h-48 overflow-y-auto">
                      {suggestions.map((patient) => (
                        <button
                          key={patient.id}
                          onClick={() => handleSuggestionClick(patient)}
                          className="w-full px-4 py-2 text-left text-sm hover:bg-gray-50 focus:bg-gray-50 focus:outline-none border-b border-gray-100 last:border-b-0"
                        >
                          <div className="font-medium text-gray-900">
                            @{patient.username}
                          </div>
                          {patient.display && patient.display !== patient.username && (
                            <div className="text-xs text-gray-500 mt-0.5">
                              {patient.display}
                            </div>
                          )}
                        </button>
                      ))}
                    </div>
                  )}
                </div>
                
                <Button
                  onClick={handleSend}
                  disabled={!inputValue.trim() || isLoading || isCreatingActivity}
                  className="shrink-0 bg-gray-900 hover:bg-gray-800"
                  size="lg"
                >
                  {isLoading || isCreatingActivity ? (
                    <Loader2 className="h-5 w-5 animate-spin" />
                  ) : (
                    <Send className="h-5 w-5" />
                  )}
                </Button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}