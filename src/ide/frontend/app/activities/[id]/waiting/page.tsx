'use client';

import { useEffect, useState, useCallback, useRef } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { ROUTES } from '@/constants';
import {
  ArrowLeft,
  Play,
  Pause,
  RotateCcw,
  CheckCircle2,
  Circle,
  AlertCircle,
  Timer,
  Hand,
  Grip,
  Activity,
  Bluetooth,
  BluetoothOff,
  ChevronDown,
  ChevronUp,
  Clock,
  Zap,
  Target,
  TrendingUp,
  Move,
} from 'lucide-react';
import { useDeviceConnection } from '@/hooks/useDeviceConnection';
import { useSensorData, SensorReading } from '@/hooks/useSensorData';
import { useStepExecution, ExecutionStep, StepExecutionResult } from '@/hooks/useStepExecution';
import api from '@/services/api';
import { GRIP_TYPE_LABELS } from '@/constants/activity';

// Step status colors and styles
const STATUS_STYLES = {
  pending: {
    bg: 'bg-gray-100',
    border: 'border-gray-200',
    text: 'text-gray-500',
    icon: 'bg-gray-200 text-gray-500',
    label: 'Aguardando',
  },
  in_progress: {
    bg: 'bg-blue-50',
    border: 'border-blue-400 ring-2 ring-blue-100',
    text: 'text-blue-700',
    icon: 'bg-blue-500 text-white',
    label: 'Em execucao',
  },
  completed: {
    bg: 'bg-green-50',
    border: 'border-green-300',
    text: 'text-green-700',
    icon: 'bg-green-500 text-white',
    label: 'Concluido',
  },
  partial: {
    bg: 'bg-amber-50',
    border: 'border-amber-300',
    text: 'text-amber-700',
    icon: 'bg-amber-500 text-white',
    label: 'Parcial',
  },
  failed: {
    bg: 'bg-red-50',
    border: 'border-red-300',
    text: 'text-red-700',
    icon: 'bg-red-500 text-white',
    label: 'Falhou',
  },
};

// Finger names in Portuguese
const FINGER_NAMES: Record<string, string> = {
  thumb: 'Polegar',
  index: 'Indicador',
  middle: 'Medio',
  ring: 'Anelar',
  pinky: 'Mindinho',
};

interface Activity {
  id: number;
  type: string;
  patient: { username: string };
  steps?: any[];
  source_code?: string;
}

export default function ActivityExecutionPage() {
  const router = useRouter();
  const params = useParams();
  const activityId = Number(params?.id);

  // Device connection
  const { isConnected, gattServer } = useDeviceConnection();
  const { startNotifications } = useSensorData({ gattServer });

  // Activity data
  const [activity, setActivity] = useState<Activity | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // UI state
  const [showSensors, setShowSensors] = useState(false);
  const [isSaving, setIsSaving] = useState(false);

  // Sensor visualization
  const [sensorData, setSensorData] = useState<SensorReading>({
    thumb: 0,
    index: 0,
    middle: 0,
    ring: 0,
    pinky: 0,
    palm: 0,
  });

  // Step execution hook
  const {
    execution,
    currentStep,
    isRunning,
    isPaused,
    isCompleted,
    progress,
    start,
    pause,
    resume,
    stop,
    reset,
    updateSensorValue,
    processSensorReading,
    saveResult,
  } = useStepExecution({
    activityId,
    steps: activity?.steps || [],
  });

  // Load activity data
  useEffect(() => {
    const loadActivity = async () => {
      try {
        setIsLoading(true);
        const response = await api.get(`/api/activities/${activityId}`);
        setActivity(response.data);
        setError(null);
      } catch (err) {
        console.error('Error loading activity:', err);
        setError('Erro ao carregar atividade');
      } finally {
        setIsLoading(false);
      }
    };

    if (activityId) {
      loadActivity();
    }
  }, [activityId]);

  // Refs for sensor processing functions to avoid useEffect re-runs
  const updateSensorValueRef = useRef(updateSensorValue);
  const processSensorReadingRef = useRef(processSensorReading);

  // Keep refs updated
  useEffect(() => {
    updateSensorValueRef.current = updateSensorValue;
    processSensorReadingRef.current = processSensorReading;
  }, [updateSensorValue, processSensorReading]);

  // Connect to sensor notifications - only reconnect when connection changes
  useEffect(() => {
    if (!isConnected || !gattServer) return;

    let cleanup: (() => void) | null = null;
    let isActive = true;

    const connectSensors = async () => {
      try {
        cleanup = await startNotifications((data) => {
          if (!isActive) return;
          setSensorData(data);
          updateSensorValueRef.current(data);
          processSensorReadingRef.current(data);
        });
      } catch (err) {
        console.error('Error connecting to sensors:', err);
      }
    };

    connectSensors();

    return () => {
      isActive = false;
      cleanup?.();
    };
  }, [isConnected, gattServer, startNotifications]);

  // Simulate sensor data when disconnected (for testing) - only when running and not paused
  useEffect(() => {
    if (isConnected) return;
    if (!isRunning || isPaused) return;

    const interval = setInterval(() => {
      const simulatedData: SensorReading = {
        thumb: Math.random() * 600 + 200,
        index: Math.random() * 600 + 200,
        middle: Math.random() * 500 + 150,
        ring: Math.random() * 400 + 100,
        pinky: Math.random() * 300 + 50,
        palm: 0,
      };
      setSensorData(simulatedData);
      updateSensorValueRef.current(simulatedData);
      processSensorReadingRef.current(simulatedData);
    }, 200);

    return () => clearInterval(interval);
  }, [isConnected, isRunning, isPaused]);

  // Auto-save and redirect when completed
  useEffect(() => {
    if (isCompleted && !isSaving) {
      const saveAndRedirect = async () => {
        setIsSaving(true);
        try {
          await saveResult();
          // Small delay for UX
          setTimeout(() => {
            router.push(`/activities/${activityId}/result`);
          }, 500);
        } catch (err) {
          console.error('Error saving result:', err);
          setError('Erro ao salvar resultado');
          setIsSaving(false);
        }
      };
      saveAndRedirect();
    }
  }, [isCompleted, isSaving, saveResult, router, activityId]);

  // Handle restart
  const handleRestart = useCallback(() => {
    reset();
  }, [reset]);

  // Get step icon
  const getStepIcon = (step: ExecutionStep, size: 'sm' | 'lg' = 'sm') => {
    const sizeClass = size === 'lg' ? 'h-8 w-8' : 'h-5 w-5';
    switch (step.type) {
      case 'grip':
        return <Grip className={sizeClass} />;
      case 'hold':
        return <Timer className={sizeClass} />;
      case 'release':
        return <Hand className={sizeClass} />;
      case 'free_movement':
        return <Move className={sizeClass} />;
      default:
        return <Circle className={sizeClass} />;
    }
  };

  // Get step status icon
  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle2 className="h-4 w-4" />;
      case 'partial':
        return <AlertCircle className="h-4 w-4" />;
      case 'failed':
        return <AlertCircle className="h-4 w-4" />;
      case 'in_progress':
        return <Activity className="h-4 w-4 animate-pulse" />;
      default:
        return null;
    }
  };

  // Get grip type label
  const getGripTypeLabel = (gripType?: string) => {
    if (!gripType) return '';
    return GRIP_TYPE_LABELS[gripType as keyof typeof GRIP_TYPE_LABELS] || gripType;
  };

  // Get step title
  const getStepTitle = (step: ExecutionStep) => {
    switch (step.type) {
      case 'grip':
        return `Preensao ${getGripTypeLabel(step.gripType)}`;
      case 'hold':
        return `Manter por ${step.targetDuration}s`;
      case 'release':
        return 'Soltar';
      case 'free_movement':
        return 'Movimento Livre';
      default:
        return 'Passo';
    }
  };

  // Calculate total force
  const totalForce = Math.round(
    (sensorData.thumb + sensorData.index + sensorData.middle + sensorData.ring + sensorData.pinky) / 5
  );

  if (isLoading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4" />
          <p className="text-gray-600">Carregando atividade...</p>
        </div>
      </div>
    );
  }

  if (error || !activity) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center p-8">
        <Card className="max-w-md w-full">
          <CardContent className="pt-6 text-center">
            <AlertCircle className="h-12 w-12 text-red-500 mx-auto mb-4" />
            <h2 className="text-xl font-semibold text-gray-900 mb-2">Erro</h2>
            <p className="text-gray-600 mb-4">{error || 'Atividade nao encontrada'}</p>
            <Link href={ROUTES.ACTIVITIES}>
              <Button variant="outline">
                <ArrowLeft className="h-4 w-4 mr-2" />
                Voltar para Atividades
              </Button>
            </Link>
          </CardContent>
        </Card>
      </div>
    );
  }

  // Saving state
  if (isSaving) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-green-600 mx-auto mb-4" />
          <p className="text-gray-600 font-medium">Salvando resultado...</p>
          <p className="text-gray-500 text-sm mt-2">Voce sera redirecionado em instantes</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Link href={ROUTES.ACTIVITIES}>
                <Button variant="ghost" size="sm">
                  <ArrowLeft className="h-4 w-4 mr-2" />
                  Sair
                </Button>
              </Link>
              <div className="border-l border-gray-200 pl-4">
                <h1 className="text-lg font-semibold text-gray-900">{activity.type}</h1>
                <p className="text-sm text-gray-500">
                  {activity.patient?.username || 'Paciente'}
                </p>
              </div>
            </div>

            <div className="flex items-center gap-3">
              {/* Connection Status Badge */}
              <div
                className={`flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-medium ${
                  isConnected
                    ? 'bg-green-100 text-green-700'
                    : 'bg-amber-100 text-amber-700'
                }`}
              >
                {isConnected ? (
                  <>
                    <Bluetooth className="h-3.5 w-3.5" />
                    Conectado
                  </>
                ) : (
                  <>
                    <BluetoothOff className="h-3.5 w-3.5" />
                    Simulacao
                  </>
                )}
              </div>

              {/* Sensor Toggle Button */}
              <Button
                variant="outline"
                size="sm"
                onClick={() => setShowSensors(!showSensors)}
                className="gap-2"
              >
                <Activity className="h-4 w-4" />
                <span className="font-mono text-xs">{totalForce}N</span>
                {showSensors ? (
                  <ChevronUp className="h-3 w-3" />
                ) : (
                  <ChevronDown className="h-3 w-3" />
                )}
              </Button>

              {/* Control Buttons */}
              {!isRunning && !isPaused && !isCompleted && (
                <Button onClick={start} className="gap-2">
                  <Play className="h-4 w-4" />
                  Iniciar
                </Button>
              )}

              {isRunning && (
                <Button onClick={pause} variant="secondary" className="gap-2">
                  <Pause className="h-4 w-4" />
                  Pausar
                </Button>
              )}

              {isPaused && (
                <>
                  <Button onClick={resume} className="gap-2">
                    <Play className="h-4 w-4" />
                    Retomar
                  </Button>
                  <Button onClick={handleRestart} variant="outline" className="gap-2">
                    <RotateCcw className="h-4 w-4" />
                  </Button>
                </>
              )}
            </div>
          </div>

          {/* Sensor Dropdown */}
          {showSensors && (
            <div className="mt-4 p-4 bg-gray-50 rounded-lg border border-gray-200">
              <div className="grid grid-cols-5 gap-4">
                {Object.entries(sensorData)
                  .filter(([key]) => key !== 'palm')
                  .map(([finger, force]) => (
                    <div key={finger} className="text-center">
                      <div className="text-xs text-gray-500 mb-1">{FINGER_NAMES[finger]}</div>
                      <div className="h-16 bg-gray-200 rounded-full relative overflow-hidden">
                        <div
                          className={`absolute bottom-0 left-0 right-0 transition-all duration-200 rounded-full ${
                            (force as number) > 500
                              ? 'bg-green-500'
                              : (force as number) > 200
                              ? 'bg-blue-500'
                              : 'bg-gray-400'
                          }`}
                          style={{ height: `${Math.min(((force as number) / 1023) * 100, 100)}%` }}
                        />
                      </div>
                      <div className="text-xs font-mono font-medium mt-1">{Math.round(force as number)}</div>
                    </div>
                  ))}
              </div>
              {!isConnected && (
                <p className="text-xs text-amber-600 text-center mt-3">
                  Dados simulados - conecte a luva para dados reais
                </p>
              )}
            </div>
          )}

          {/* Progress Bar */}
          {(isRunning || isPaused) && (
            <div className="mt-4">
              <div className="flex items-center justify-between text-xs text-gray-500 mb-1">
                <span>Progresso</span>
                <span>{Math.round(progress)}%</span>
              </div>
              <div className="h-1.5 bg-gray-200 rounded-full overflow-hidden">
                <div
                  className="h-full bg-blue-600 transition-all duration-300 rounded-full"
                  style={{ width: `${progress}%` }}
                />
              </div>
            </div>
          )}
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-6">
        {/* Current Step Card - Only during execution */}
        {currentStep && (isRunning || isPaused) && (
          <Card className="mb-6 border-2 border-blue-500 bg-gradient-to-r from-blue-50 to-white overflow-hidden">
            <CardContent className="p-6">
              <div className="flex items-start gap-6">
                {/* Step Icon */}
                <div className={`flex-shrink-0 w-20 h-20 rounded-2xl flex items-center justify-center ${
                  isPaused ? 'bg-amber-100 text-amber-600' : 'bg-blue-600 text-white'
                }`}>
                  {getStepIcon(currentStep, 'lg')}
                </div>

                {/* Step Info */}
                <div className="flex-1">
                  <div className="flex items-center gap-3 mb-2">
                    <span className="text-sm font-medium text-blue-600 bg-blue-100 px-2 py-0.5 rounded">
                      Passo {currentStep.index + 1} de {execution.steps.length}
                    </span>
                    {isPaused && (
                      <span className="text-sm font-medium text-amber-600 bg-amber-100 px-2 py-0.5 rounded animate-pulse">
                        PAUSADO
                      </span>
                    )}
                  </div>

                  <h2 className="text-2xl font-bold text-gray-900 mb-1">
                    {getStepTitle(currentStep)}
                  </h2>
                  <p className="text-gray-600">{currentStep.description}</p>

                  {/* Hold Timer */}
                  {currentStep.type === 'hold' && currentStep.remainingTime !== undefined && (
                    <div className="mt-4">
                      <div className="flex items-center gap-4">
                        <div className="flex items-center gap-2">
                          <Clock className="h-5 w-5 text-blue-600" />
                          <span className="text-3xl font-mono font-bold text-blue-600">
                            {currentStep.remainingTime}s
                          </span>
                        </div>
                        <div className="flex-1 h-3 bg-gray-200 rounded-full overflow-hidden">
                          <div
                            className="h-full bg-blue-600 transition-all duration-100 rounded-full"
                            style={{
                              width: `${((currentStep.targetDuration! - currentStep.remainingTime) / currentStep.targetDuration!) * 100}%`,
                            }}
                          />
                        </div>
                      </div>
                    </div>
                  )}

                  {/* Force Indicator for Grip */}
                  {currentStep.type === 'grip' && (
                    <div className="mt-4">
                      <div className="flex items-center gap-2 mb-2">
                        <Zap className="h-4 w-4 text-gray-500" />
                        <span className="text-sm text-gray-600">Forca detectada</span>
                        <span className="text-sm font-mono font-bold text-gray-900 ml-auto">
                          {totalForce}N / {currentStep.forceThreshold}N
                        </span>
                      </div>
                      <div className="h-3 bg-gray-200 rounded-full overflow-hidden">
                        <div
                          className={`h-full transition-all duration-200 rounded-full ${
                            totalForce >= currentStep.forceThreshold
                              ? 'bg-green-500'
                              : totalForce >= currentStep.forceThreshold * 0.5
                              ? 'bg-amber-500'
                              : 'bg-blue-500'
                          }`}
                          style={{
                            width: `${Math.min((totalForce / currentStep.forceThreshold) * 100, 100)}%`,
                          }}
                        />
                      </div>
                    </div>
                  )}

                  {/* Release Indicator */}
                  {currentStep.type === 'release' && (
                    <div className="mt-4 p-3 bg-blue-100 rounded-lg">
                      <p className="text-sm text-blue-700 font-medium">
                        Solte o objeto e mantenha a mao relaxada
                      </p>
                    </div>
                  )}

                  {/* Free Movement Indicator */}
                  {currentStep.type === 'free_movement' && (
                    <div className="mt-4">
                      <div className="p-3 bg-purple-100 rounded-lg mb-3">
                        <p className="text-sm text-purple-700 font-medium">
                          {currentStep.description}
                        </p>
                      </div>
                      {currentStep.remainingTime !== undefined && (
                        <div className="flex items-center gap-4">
                          <div className="flex items-center gap-2">
                            <Clock className="h-5 w-5 text-purple-600" />
                            <span className="text-3xl font-mono font-bold text-purple-600">
                              {currentStep.remainingTime}s
                            </span>
                          </div>
                          <div className="flex-1 h-3 bg-gray-200 rounded-full overflow-hidden">
                            <div
                              className="h-full bg-purple-600 transition-all duration-100 rounded-full"
                              style={{
                                width: `${((currentStep.targetDuration! - currentStep.remainingTime) / currentStep.targetDuration!) * 100}%`,
                              }}
                            />
                          </div>
                        </div>
                      )}
                      <div className="mt-3 flex items-center gap-2">
                        <Activity className="h-4 w-4 text-gray-500" />
                        <span className="text-sm text-gray-600">Registrando dados do sensor...</span>
                        <span className="text-sm font-mono font-bold text-gray-900 ml-auto">
                          {totalForce}N
                        </span>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Steps Timeline */}
        <Card>
          <CardHeader className="pb-4">
            <CardTitle className="text-lg flex items-center gap-2">
              <Target className="h-5 w-5 text-blue-600" />
              Sequencia de Passos
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="relative">
              {/* Timeline Line */}
              <div className="absolute left-6 top-0 bottom-0 w-0.5 bg-gray-200" />

              {/* Steps */}
              <div className="space-y-4">
                {execution.steps.map((step, index) => {
                  const styles = STATUS_STYLES[step.status];
                  const isActive = step.status === 'in_progress';

                  return (
                    <div
                      key={`${step.id}-${index}`}
                      className={`relative flex items-start gap-4 p-4 rounded-xl border-2 transition-all ${styles.bg} ${styles.border} ${
                        isActive ? 'shadow-md' : ''
                      }`}
                    >
                      {/* Step Number/Icon */}
                      <div
                        className={`relative flex-shrink-0 w-12 h-12 rounded-xl flex items-center justify-center font-bold ${styles.icon} ${
                          isActive ? 'animate-pulse' : ''
                        }`}
                      >
                        {step.status === 'pending' ? (
                          <span className="text-lg">{index + 1}</span>
                        ) : step.status === 'in_progress' ? (
                          getStepIcon(step)
                        ) : (
                          getStatusIcon(step.status)
                        )}
                      </div>

                      {/* Step Content */}
                      <div className="flex-1 min-w-0">
                        <div className="flex items-center justify-between mb-1">
                          <h3 className={`font-semibold ${styles.text}`}>
                            {getStepTitle(step)}
                          </h3>
                          <span className={`text-xs font-medium px-2 py-1 rounded-full ${styles.icon}`}>
                            {styles.label}
                          </span>
                        </div>
                        <p className="text-sm text-gray-600 line-clamp-1">{step.description}</p>

                        {/* Completed step stats */}
                        {(step.status === 'completed' || step.status === 'partial') && (
                          <div className="flex items-center gap-4 mt-2 text-xs text-gray-500">
                            {step.avgForce !== undefined && (
                              <span className="flex items-center gap-1">
                                <TrendingUp className="h-3 w-3" />
                                {Math.round(step.avgForce)}N media
                              </span>
                            )}
                            {step.actualDuration !== undefined && (
                              <span className="flex items-center gap-1">
                                <Clock className="h-3 w-3" />
                                {step.actualDuration.toFixed(1)}s
                              </span>
                            )}
                          </div>
                        )}
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Instructions - Only before starting */}
        {execution.status === 'idle' && (
          <Card className="mt-6">
            <CardHeader>
              <CardTitle className="text-lg">Como funciona</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="flex items-start gap-3 p-4 bg-gray-50 rounded-lg">
                  <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center font-bold">
                    1
                  </div>
                  <div>
                    <h4 className="font-medium text-gray-900">Inicie o exercicio</h4>
                    <p className="text-sm text-gray-600">Clique em Iniciar quando estiver pronto</p>
                  </div>
                </div>
                <div className="flex items-start gap-3 p-4 bg-gray-50 rounded-lg">
                  <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center font-bold">
                    2
                  </div>
                  <div>
                    <h4 className="font-medium text-gray-900">Siga os passos</h4>
                    <p className="text-sm text-gray-600">Execute cada preensao conforme indicado</p>
                  </div>
                </div>
                <div className="flex items-start gap-3 p-4 bg-gray-50 rounded-lg">
                  <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center font-bold">
                    3
                  </div>
                  <div>
                    <h4 className="font-medium text-gray-900">Veja os resultados</h4>
                    <p className="text-sm text-gray-600">Ao finalizar, voce vera suas estatisticas</p>
                  </div>
                </div>
              </div>
              {!isConnected && (
                <div className="mt-4 p-3 bg-amber-50 border border-amber-200 rounded-lg">
                  <p className="text-sm text-amber-700">
                    <BluetoothOff className="h-4 w-4 inline mr-2" />
                    Luva nao conectada. O exercicio usara dados simulados para demonstracao.
                  </p>
                </div>
              )}
            </CardContent>
          </Card>
        )}
      </main>
    </div>
  );
}
