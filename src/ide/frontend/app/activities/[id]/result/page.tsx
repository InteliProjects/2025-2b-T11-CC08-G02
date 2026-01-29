'use client';

import { useState, useEffect } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import {
  CheckCircle2,
  XCircle,
  AlertCircle,
  ArrowLeft,
  Clock,
  Code,
  Trophy,
  TrendingUp,
  Zap,
  Target,
  Timer,
  Grip,
  Hand,
  BarChart3,
  Activity,
  Calendar,
  User,
  Stethoscope,
  Play,
  Copy,
  X,
  Move,
} from 'lucide-react';
import { ROUTES, GRIP_TYPE_LABELS } from '@/constants';
import { ResultStatus } from '@/types';
import { BarChart, LineChart } from '@/components/charts';
import { useActivityResult } from '@/hooks/useActivityResult';
import SourceCodeModal from '@/components/SourceCodeModal';
import api from '@/services/api';

const STATUS_CONFIG = {
  success: {
    icon: CheckCircle2,
    color: 'text-green-600',
    bg: 'bg-green-50',
    border: 'border-green-200',
    label: 'Sucesso',
  },
  partial: {
    icon: AlertCircle,
    color: 'text-amber-600',
    bg: 'bg-amber-50',
    border: 'border-amber-200',
    label: 'Parcial',
  },
  failed: {
    icon: XCircle,
    color: 'text-red-600',
    bg: 'bg-red-50',
    border: 'border-red-200',
    label: 'Falhou',
  },
  pending: {
    icon: Clock,
    color: 'text-gray-400',
    bg: 'bg-gray-50',
    border: 'border-gray-200',
    label: 'Pendente',
  },
};

const STRENGTH_CONFIG = {
  strong: { label: 'Forte', color: 'text-green-600', bg: 'bg-green-100' },
  moderate: { label: 'Moderada', color: 'text-amber-600', bg: 'bg-amber-100' },
  weak: { label: 'Fraca', color: 'text-red-600', bg: 'bg-red-100' },
};

const getStatusIcon = (status: ResultStatus) => {
  const config = STATUS_CONFIG[status];
  const Icon = config.icon;
  return <Icon className={`h-5 w-5 ${config.color}`} />;
};

const getStepIcon = (type: string) => {
  switch (type) {
    case 'grip':
      return <Grip className="h-4 w-4" />;
    case 'hold':
      return <Timer className="h-4 w-4" />;
    case 'release':
      return <Hand className="h-4 w-4" />;
    case 'free_movement':
      return <Move className="h-4 w-4" />;
    default:
      return <Target className="h-4 w-4" />;
  }
};

// Replicate Modal Component
function ReplicateModal({
  isOpen,
  onClose,
  activityId,
  originalName,
  sourceCode,
  steps,
}: {
  isOpen: boolean;
  onClose: () => void;
  activityId: number;
  originalName: string;
  sourceCode: string;
  steps: any[];
}) {
  const router = useRouter();
  const [newName, setNewName] = useState('');
  const [patients, setPatients] = useState<any[]>([]);
  const [selectedPatient, setSelectedPatient] = useState<number | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Atualiza o nome quando o modal abre ou quando originalName muda
  useEffect(() => {
    if (isOpen && originalName && originalName !== 'Carregando') {
      setNewName(`${originalName} (cópia)`);
    }
  }, [isOpen, originalName]);

  useEffect(() => {
    if (isOpen) {
      // Fetch patients
      api.get('/api/patients').then((response) => {
        const patientsList = response.data.patients || response.data || [];
        setPatients(patientsList);
      }).catch((err) => {
        console.error('Error fetching patients:', err);
      });
    }
  }, [isOpen]);

  const handleReplicate = async () => {
    if (!selectedPatient) {
      setError('Selecione um paciente');
      return;
    }

    setIsLoading(true);
    setError(null);

    try {
      // Get current user (therapist)
      const userResponse = await api.get('/api/users/me');
      const therapistId = userResponse.data.id;

      // Create new activity
      const newActivity = await api.post('/api/activities', {
        type: newName,
        patient_id: selectedPatient,
        therapist_id: therapistId,
        status: 'pending',
        date: new Date().toISOString(),
        source_code: sourceCode,
        steps: steps,
      });

      // Redirect to the new activity result page
      router.push(`/activities/${newActivity.data.id}/result`);
      onClose();
    } catch (err) {
      console.error('Error replicating activity:', err);
      setError('Erro ao replicar atividade');
    } finally {
      setIsLoading(false);
    }
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center">
      <div className="absolute inset-0 bg-black/50" onClick={onClose} />
      <div className="relative bg-white rounded-xl shadow-xl w-full max-w-lg mx-4 p-6">
        <button
          onClick={onClose}
          className="absolute top-4 right-4 text-gray-400 hover:text-gray-600"
        >
          <X className="h-5 w-5" />
        </button>

        <div className="flex items-center gap-3 mb-6">
          <div className="w-10 h-10 rounded-lg bg-blue-100 flex items-center justify-center">
            <Copy className="h-5 w-5 text-blue-600" />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-gray-900">Replicar Atividade</h2>
            <p className="text-sm text-gray-500">Crie uma copia para outro paciente</p>
          </div>
        </div>

        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Nome da Atividade
            </label>
            <input
              type="text"
              value={newName}
              onChange={(e) => setNewName(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              placeholder="Nome da atividade"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Paciente
            </label>
            <select
              value={selectedPatient || ''}
              onChange={(e) => setSelectedPatient(Number(e.target.value))}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
            >
              <option value="">Selecione um paciente</option>
              {patients.map((patient) => (
                <option key={patient.id} value={patient.id}>
                  {patient.username}
                </option>
              ))}
            </select>
          </div>

          {error && (
            <p className="text-sm text-red-600">{error}</p>
          )}

          <div className="flex gap-3 pt-2">
            <Button
              variant="outline"
              onClick={onClose}
              className="flex-1"
              disabled={isLoading}
            >
              Cancelar
            </Button>
            <Button
              onClick={handleReplicate}
              className="flex-1"
              disabled={isLoading || !selectedPatient}
            >
              {isLoading ? 'Criando...' : 'Criar Atividade'}
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default function ActivityResultPage() {
  const params = useParams();
  const idParam = Array.isArray(params?.id) ? params?.id[0] : (params?.id as string | undefined);
  const activityId = Number(idParam);

  const [isCodeModalOpen, setIsCodeModalOpen] = useState(false);
  const [isReplicateModalOpen, setIsReplicateModalOpen] = useState(false);

  const {
    activityData,
    selectedStep,
    setSelectedStep,
    statusChartData,
    strengthChartData,
    getStatusLabel,
    getStrengthLabel,
    refreshActivity,
    hasResults,
  } = useActivityResult(activityId);

  // Calculate additional stats
  const successRate = activityData.summary.totalSteps > 0
    ? Math.round((activityData.summary.successSteps / activityData.summary.totalSteps) * 100)
    : 0;

  const completionRate = activityData.summary.totalSteps > 0
    ? Math.round((activityData.summary.completedSteps / activityData.summary.totalSteps) * 100)
    : 0;

  // Determine overall status
  const overallStatus: ResultStatus = activityData.summary.failedSteps === 0 && activityData.summary.partialSteps === 0 && activityData.summary.successSteps > 0
    ? 'success'
    : activityData.summary.successSteps > 0 || activityData.summary.partialSteps > 0
    ? 'partial'
    : activityData.summary.totalSteps === activityData.summary.pendingSteps
    ? 'pending'
    : 'failed';

  const overallConfig = STATUS_CONFIG[overallStatus];
  const OverallIcon = overallConfig.icon;

  // Get original steps from activity for replication
  const originalSteps = activityData.steps.map((s) => ({
    type: s.type,
    gripType: s.gripType,
    duration: s.duration,
  }));

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Link href={ROUTES.ACTIVITIES}>
                <Button variant="ghost" size="sm">
                  <ArrowLeft className="mr-2 h-4 w-4" />
                  Voltar
                </Button>
              </Link>
              <div className="border-l border-gray-200 pl-4">
                <h1 className="text-lg font-semibold text-gray-900">{activityData.name}</h1>
                <p className="text-sm text-gray-500">{activityData.patientName}</p>
              </div>
            </div>

            <div className="flex items-center gap-3">
              {/* Overall Status Badge - Smaller */}
              <div className={`flex items-center gap-2 px-3 py-1.5 rounded-full text-sm font-medium ${overallConfig.bg} ${overallConfig.color} border ${overallConfig.border}`}>
                <OverallIcon className="h-4 w-4" />
                {overallConfig.label}
              </div>

              {/* Action Buttons */}
              <Button
                variant="outline"
                size="sm"
                onClick={() => setIsCodeModalOpen(true)}
                className="gap-2"
              >
                <Code className="h-4 w-4" />
                Codigo
              </Button>

              <Button
                variant="outline"
                size="sm"
                onClick={() => setIsReplicateModalOpen(true)}
                className="gap-2"
              >
                <Copy className="h-4 w-4" />
                Replicar Atividade
              </Button>

              <Link href={`/activities/${activityId}/waiting`}>
                <Button size="sm" className="gap-2">
                  <Play className="h-4 w-4" />
                  Executar Atividade
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </header>

      <main className="container mx-auto px-4 py-6">
        {/* Stats Row */}
        {hasResults && (
          <div className="grid grid-cols-4 gap-4 mb-6">
            <Card>
              <CardContent className="p-4">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-lg bg-green-100 flex items-center justify-center">
                    <TrendingUp className="h-5 w-5 text-green-600" />
                  </div>
                  <div>
                    <p className="text-2xl font-bold text-gray-900">{successRate}%</p>
                    <p className="text-xs text-gray-500">Taxa de Sucesso</p>
                  </div>
                </div>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="p-4">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-lg bg-blue-100 flex items-center justify-center">
                    <Target className="h-5 w-5 text-blue-600" />
                  </div>
                  <div>
                    <p className="text-2xl font-bold text-gray-900">{completionRate}%</p>
                    <p className="text-xs text-gray-500">Conclusao</p>
                  </div>
                </div>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="p-4">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-lg bg-purple-100 flex items-center justify-center">
                    <Timer className="h-5 w-5 text-purple-600" />
                  </div>
                  <div>
                    <p className="text-2xl font-bold text-gray-900">{activityData.summary.totalDuration}s</p>
                    <p className="text-xs text-gray-500">Duracao Total</p>
                  </div>
                </div>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="p-4">
                <div className="flex items-center gap-3">
                  <div className={`w-10 h-10 rounded-lg flex items-center justify-center ${
                    STRENGTH_CONFIG[activityData.summary.averageStrength]?.bg || 'bg-gray-100'
                  }`}>
                    <Zap className={`h-5 w-5 ${
                      STRENGTH_CONFIG[activityData.summary.averageStrength]?.color || 'text-gray-600'
                    }`} />
                  </div>
                  <div>
                    <p className={`text-2xl font-bold ${
                      STRENGTH_CONFIG[activityData.summary.averageStrength]?.color || 'text-gray-900'
                    }`}>
                      {STRENGTH_CONFIG[activityData.summary.averageStrength]?.label || '-'}
                    </p>
                    <p className="text-xs text-gray-500">Forca Media</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        )}

        <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
          {/* Main Content - Steps and Charts */}
          <div className="lg:col-span-2 space-y-6">
            {/* Steps Section */}
            <Card>
              <CardHeader className="pb-4">
                <CardTitle className="flex items-center gap-2 text-base">
                  <Target className="h-5 w-5 text-blue-600" />
                  Detalhes dos Passos
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {activityData.steps.map((step, index) => {
                    const statusConfig = STATUS_CONFIG[step.status as keyof typeof STATUS_CONFIG] || STATUS_CONFIG.pending;
                    const isSelected = selectedStep === step.id;

                    return (
                      <div
                        key={step.id}
                        className={`
                          rounded-xl border-2 p-4 cursor-pointer transition-all
                          ${isSelected ? `${statusConfig.border} ${statusConfig.bg} shadow-sm` : 'border-gray-200 bg-white hover:border-gray-300'}
                        `}
                        onClick={() => setSelectedStep(isSelected ? null : step.id)}
                      >
                        <div className="flex items-center gap-4">
                          {/* Step Number */}
                          <div className={`
                            flex-shrink-0 w-10 h-10 rounded-lg flex items-center justify-center font-bold text-sm
                            ${step.status === 'pending' ? 'bg-gray-100 text-gray-500' : `${statusConfig.bg} ${statusConfig.color}`}
                          `}>
                            {step.status === 'pending' ? index + 1 : getStatusIcon(step.status as ResultStatus)}
                          </div>

                          {/* Step Info */}
                          <div className="flex-1 min-w-0">
                            <div className="flex items-center gap-2 mb-1">
                              {getStepIcon(step.type)}
                              <span className="font-medium text-gray-900">{step.description}</span>
                            </div>
                            <div className="flex items-center gap-3 text-xs text-gray-500">
                              <span className="capitalize">{step.type}</span>
                              {step.type === 'grip' && step.gripType && (
                                <span className="px-2 py-0.5 bg-gray-100 rounded-full">
                                  {GRIP_TYPE_LABELS[step.gripType] || step.gripType}
                                </span>
                              )}
                              {step.type === 'hold' && step.duration && (
                                <span>{step.duration}s</span>
                              )}
                              {step.avgForce !== undefined && step.avgForce > 0 && (
                                <span className="px-2 py-0.5 bg-blue-50 text-blue-600 rounded-full">
                                  {Math.round(step.avgForce)}N media
                                </span>
                              )}
                            </div>
                          </div>

                          {/* Status Badge */}
                          <div className={`
                            flex-shrink-0 px-3 py-1 rounded-full text-xs font-medium
                            ${statusConfig.bg} ${statusConfig.color}
                          `}>
                            {statusConfig.label}
                          </div>
                        </div>

                        {/* Expanded Details */}
                        {isSelected && (
                          <div className="mt-4 pt-4 border-t border-gray-200">
                            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                              <div className="text-center p-3 bg-white rounded-lg border">
                                <p className="text-lg font-bold text-gray-900">
                                  {step.type === 'grip' && step.gripType ? (GRIP_TYPE_LABELS[step.gripType] || step.gripType) : '-'}
                                </p>
                                <p className="text-xs text-gray-500">Tipo</p>
                              </div>
                              <div className="text-center p-3 bg-white rounded-lg border">
                                <p className="text-lg font-bold text-gray-900">
                                  {step.actualDuration ? `${step.actualDuration.toFixed(1)}s` : step.duration ? `${step.duration}s` : '-'}
                                </p>
                                <p className="text-xs text-gray-500">Duracao</p>
                              </div>
                              <div className="text-center p-3 bg-white rounded-lg border">
                                <p className="text-lg font-bold text-gray-900">
                                  {step.maxForce ? `${Math.round(step.maxForce)}N` : '-'}
                                </p>
                                <p className="text-xs text-gray-500">Forca Max</p>
                              </div>
                              <div className="text-center p-3 bg-white rounded-lg border">
                                <p className={`text-lg font-bold ${statusConfig.color}`}>
                                  {statusConfig.label}
                                </p>
                                <p className="text-xs text-gray-500">Resultado</p>
                              </div>
                            </div>
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              </CardContent>
            </Card>

            {/* Charts Section */}
            <Card>
              <CardHeader className="pb-4">
                <CardTitle className="flex items-center gap-2 text-base">
                  <BarChart3 className="h-5 w-5 text-blue-600" />
                  Analise Grafica
                </CardTitle>
              </CardHeader>
              <CardContent>
                {hasResults ? (
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div>
                      <h3 className="text-sm font-semibold text-gray-900 mb-3">
                        Distribuicao de Resultados
                      </h3>
                      <div className="h-48">
                        <BarChart data={statusChartData} />
                      </div>
                    </div>
                    <div>
                      <h3 className="text-sm font-semibold text-gray-900 mb-3">
                        Forca por Passo (N)
                      </h3>
                      <div className="h-48">
                        <LineChart data={strengthChartData} />
                      </div>
                    </div>
                  </div>
                ) : (
                  <div className="h-48 flex items-center justify-center">
                    <div className="text-center text-gray-500">
                      <Clock className="h-12 w-12 mx-auto mb-3 text-gray-300" />
                      <p className="text-sm">Execute a atividade para ver os graficos</p>
                    </div>
                  </div>
                )}
              </CardContent>
            </Card>
          </div>

          {/* Sidebar - Stats */}
          <div className="space-y-6">
            {/* Summary Card */}
            <Card>
              <CardHeader className="pb-4">
                <CardTitle className="flex items-center gap-2 text-base">
                  <Trophy className="h-5 w-5 text-amber-500" />
                  Resumo
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {/* Steps Stats */}
                <div className="grid grid-cols-2 gap-3">
                  <div className="p-3 bg-gray-50 rounded-lg text-center">
                    <p className="text-2xl font-bold text-gray-900">
                      {activityData.summary.totalSteps}
                    </p>
                    <p className="text-xs text-gray-500">Total</p>
                  </div>
                  <div className="p-3 bg-green-50 rounded-lg text-center">
                    <p className="text-2xl font-bold text-green-600">
                      {activityData.summary.successSteps}
                    </p>
                    <p className="text-xs text-gray-500">Sucesso</p>
                  </div>
                  <div className="p-3 bg-amber-50 rounded-lg text-center">
                    <p className="text-2xl font-bold text-amber-600">
                      {activityData.summary.partialSteps}
                    </p>
                    <p className="text-xs text-gray-500">Parcial</p>
                  </div>
                  <div className="p-3 bg-red-50 rounded-lg text-center">
                    <p className="text-2xl font-bold text-red-600">
                      {activityData.summary.failedSteps}
                    </p>
                    <p className="text-xs text-gray-500">Falhou</p>
                  </div>
                </div>

                {/* Progress Bar */}
                <div>
                  <div className="flex items-center justify-between text-xs mb-1">
                    <span className="text-gray-600">Progresso</span>
                    <span className="font-medium">{completionRate}%</span>
                  </div>
                  <div className="h-2 bg-gray-200 rounded-full overflow-hidden">
                    <div className="h-full flex">
                      <div
                        className="bg-green-500 transition-all"
                        style={{ width: `${activityData.summary.totalSteps > 0 ? (activityData.summary.successSteps / activityData.summary.totalSteps) * 100 : 0}%` }}
                      />
                      <div
                        className="bg-amber-500 transition-all"
                        style={{ width: `${activityData.summary.totalSteps > 0 ? (activityData.summary.partialSteps / activityData.summary.totalSteps) * 100 : 0}%` }}
                      />
                      <div
                        className="bg-red-500 transition-all"
                        style={{ width: `${activityData.summary.totalSteps > 0 ? (activityData.summary.failedSteps / activityData.summary.totalSteps) * 100 : 0}%` }}
                      />
                    </div>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Info Card */}
            <Card>
              <CardHeader className="pb-4">
                <CardTitle className="flex items-center gap-2 text-base">
                  <Stethoscope className="h-5 w-5 text-purple-600" />
                  Informacoes
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="flex items-start gap-3">
                  <User className="h-4 w-4 text-gray-400 mt-0.5" />
                  <div>
                    <p className="text-xs text-gray-500">Paciente</p>
                    <p className="text-sm font-medium text-gray-900">{activityData.patientName}</p>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <Stethoscope className="h-4 w-4 text-gray-400 mt-0.5" />
                  <div>
                    <p className="text-xs text-gray-500">Terapeuta</p>
                    <p className="text-sm font-medium text-gray-900">{activityData.therapistName}</p>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <Calendar className="h-4 w-4 text-gray-400 mt-0.5" />
                  <div>
                    <p className="text-xs text-gray-500">Ultima execucao</p>
                    <p className="text-sm font-medium text-gray-900">
                      {activityData.completedAt
                        ? new Date(activityData.completedAt).toLocaleString('pt-BR', {
                            day: '2-digit',
                            month: '2-digit',
                            year: 'numeric',
                            hour: '2-digit',
                            minute: '2-digit',
                          })
                        : 'Nao executada'}
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </main>

      <SourceCodeModal
        isOpen={isCodeModalOpen}
        onClose={() => setIsCodeModalOpen(false)}
        activityId={activityId}
        initialCode={activityData.sourceCode || ''}
        onSave={refreshActivity}
      />

      <ReplicateModal
        isOpen={isReplicateModalOpen}
        onClose={() => setIsReplicateModalOpen(false)}
        activityId={activityId}
        originalName={activityData.name}
        sourceCode={activityData.sourceCode || ''}
        steps={originalSteps}
      />
    </div>
  );
}
