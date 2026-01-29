'use client';

import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import {
  Plus,
  Search,
  MoreVertical,
  Trash2,
  Play,
  MessageSquare,
  CheckCircle2,
  XCircle,
  AlertCircle,
  Clock,
  ChevronLeft,
  ChevronRight,
  ChevronsLeft,
  ChevronsRight,
  Loader2,
} from 'lucide-react';
import { ROUTES, ACTIVITY_STATUS_LABELS, GRIP_TYPE_LABELS } from '@/constants';
import { formatDateOnly } from '@/utils';
import { useActivitiesList, ActivityWithResults } from '@/hooks/useActivitiesList';
import { ResultStatus } from '@/types';

const getStatusColor = (status: string) => {
  switch (status) {
    case 'completed':
      return 'bg-green-100 text-green-800';
    case 'in_progress':
      return 'bg-blue-100 text-blue-800';
    case 'pending':
      return 'bg-yellow-100 text-yellow-800';
    case 'cancelled':
      return 'bg-red-100 text-red-800';
    default:
      return 'bg-gray-100 text-gray-800';
  }
};

const getStatusIcon = (status: ResultStatus, size = 'h-4 w-4') => {
  switch (status) {
    case 'success':
      return <CheckCircle2 className={`${size} text-green-600`} />;
    case 'partial':
      return <AlertCircle className={`${size} text-yellow-600`} />;
    case 'failed':
      return <XCircle className={`${size} text-red-600`} />;
    case 'pending':
      return <Clock className={`${size} text-gray-400`} />;
    default:
      return <Clock className={`${size} text-gray-400`} />;
  }
};

export default function ActivitiesPage() {
  const router = useRouter();
  const {
    searchTerm,
    setSearchTerm,
    filteredActivities,
    totalActivities,
    isLoading,
    handleDelete,
    handleRowClick,
    handleRun,
    pagination,
    goToPage,
    setPageLimit,
  } = useActivitiesList(10);

  return (
    <div className="container mx-auto p-8">
      <div className="mb-6 flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-semibold text-gray-900">Atividades</h1>
          <p className="mt-2 text-sm text-gray-600">
            Gerencie as atividades de reabilitacao
          </p>
        </div>
        <div className="flex gap-3">
          <Button
            onClick={() => router.push('/activities/chat')}
            variant="outline"
            className="gap-2"
          >
            <MessageSquare className="h-4 w-4" />
            Criar com IA
          </Button>
          <Button asChild>
            <Link href={ROUTES.ACTIVITIES_CREATE}>
              <Plus className="mr-2 h-4 w-4" />
              Nova Atividade
            </Link>
          </Button>
        </div>
      </div>

      <div className="rounded-lg border border-gray-200 bg-white shadow-sm">
        <div className="border-b border-gray-200 p-4">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-gray-400" />
            <input
              type="text"
              placeholder="Buscar por tipo, paciente ou terapeuta..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full rounded-lg border border-gray-300 bg-white pl-10 pr-4 py-2 text-sm text-gray-900 placeholder:text-gray-400 focus:border-gray-900 focus:outline-none focus:ring-1 focus:ring-gray-900"
            />
          </div>
        </div>

        <div className="overflow-x-auto">
          {isLoading ? (
            <div className="flex items-center justify-center py-12">
              <Loader2 className="h-8 w-8 animate-spin text-gray-400" />
            </div>
          ) : (
            <table className="w-full">
              <thead className="border-b border-gray-200 bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Tipo
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Paciente
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Terapeuta
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Preensao
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Tarefas
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Status
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Data
                  </th>
                  <th className="px-6 py-3 text-right text-xs font-semibold uppercase tracking-wider text-gray-700">
                    Acoes
                  </th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200 bg-white">
                {filteredActivities.length === 0 ? (
                  <tr>
                    <td colSpan={8} className="px-6 py-12 text-center text-sm text-gray-500">
                      Nenhuma atividade encontrada
                    </td>
                  </tr>
                ) : (
                  filteredActivities.map((activity) => {
                    const stepCounts = activity.stepCounts || { success: 0, partial: 0, failed: 0, pending: 0 };
                    const hasSteps = stepCounts.success + stepCounts.partial + stepCounts.failed + stepCounts.pending > 0;

                    return (
                      <tr
                        key={activity.id}
                        className="cursor-pointer transition-colors hover:bg-gray-50"
                        onClick={() => handleRowClick(activity.id)}
                      >
                        <td className="px-6 py-4">
                          <div className="font-medium text-gray-900">{activity.type}</div>
                        </td>
                        <td className="px-6 py-4">
                          <div className="text-sm text-gray-600">
                            {activity.patient?.username || '-'}
                          </div>
                        </td>
                        <td className="px-6 py-4">
                          <div className="text-sm text-gray-600">
                            {activity.therapist?.username || '-'}
                          </div>
                        </td>
                        <td className="px-6 py-4">
                          <div className="text-sm text-gray-600">
                            {activity.grip ? GRIP_TYPE_LABELS[activity.grip] : '-'}
                          </div>
                        </td>
                        <td className="px-6 py-4">
                          <div className="flex items-center gap-2">
                            {!hasSteps ? (
                              <span className="text-xs text-gray-400">-</span>
                            ) : (
                              <>
                                {stepCounts.success > 0 && (
                                  <div className="flex items-center gap-1" title={`${stepCounts.success} tarefa(s) com sucesso`}>
                                    {getStatusIcon('success', 'h-4 w-4')}
                                    <span className="text-xs font-medium text-green-700">{stepCounts.success}</span>
                                  </div>
                                )}
                                {stepCounts.partial > 0 && (
                                  <div className="flex items-center gap-1" title={`${stepCounts.partial} tarefa(s) parciais`}>
                                    {getStatusIcon('partial', 'h-4 w-4')}
                                    <span className="text-xs font-medium text-yellow-700">{stepCounts.partial}</span>
                                  </div>
                                )}
                                {stepCounts.failed > 0 && (
                                  <div className="flex items-center gap-1" title={`${stepCounts.failed} tarefa(s) falhadas`}>
                                    {getStatusIcon('failed', 'h-4 w-4')}
                                    <span className="text-xs font-medium text-red-700">{stepCounts.failed}</span>
                                  </div>
                                )}
                                {stepCounts.pending > 0 && (
                                  <div className="flex items-center gap-1" title={`${stepCounts.pending} tarefa(s) pendentes`}>
                                    {getStatusIcon('pending', 'h-4 w-4')}
                                    <span className="text-xs font-medium text-gray-500">{stepCounts.pending}</span>
                                  </div>
                                )}
                              </>
                            )}
                          </div>
                        </td>
                        <td className="px-6 py-4">
                          <span
                            className={`inline-flex rounded-full px-2.5 py-0.5 text-xs font-medium ${getStatusColor(
                              activity.status
                            )}`}
                          >
                            {ACTIVITY_STATUS_LABELS[activity.status]}
                          </span>
                        </td>
                        <td className="px-6 py-4">
                          <div className="text-sm text-gray-600">
                            {formatDateOnly(activity.date)}
                          </div>
                        </td>
                        <td className="px-6 py-4 text-right">
                          <div className="flex items-center justify-end gap-2">
                            {activity.status === 'pending' && (
                              <Button
                                size="sm"
                                variant="outline"
                                onClick={(e) => {
                                  e.stopPropagation();
                                  handleRun(activity.id);
                                }}
                                title="Executar atividade"
                              >
                                <Play className="h-4 w-4" />
                                COMECAR
                              </Button>
                            )}
                            {activity.status === 'completed' && (
                              <Button
                                size="sm"
                                variant="outline"
                                onClick={(e) => {
                                  e.stopPropagation();
                                  handleRun(activity.id);
                                }}
                                title="Executar novamente"
                              >
                                <Play className="h-4 w-4" />
                                REINICIAR
                              </Button>
                            )}
                            <DropdownMenu>
                              <DropdownMenuTrigger asChild>
                                <Button
                                  variant="ghost"
                                  size="sm"
                                  onClick={(e) => e.stopPropagation()}
                                >
                                  <MoreVertical className="h-4 w-4" />
                                </Button>
                              </DropdownMenuTrigger>
                              <DropdownMenuContent align="end">
                                <DropdownMenuItem
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    handleDelete(activity.id);
                                  }}
                                  className="text-red-600 focus:text-red-600"
                                >
                                  <Trash2 className="mr-2 h-4 w-4" />
                                  Deletar
                                </DropdownMenuItem>
                              </DropdownMenuContent>
                            </DropdownMenu>
                          </div>
                        </td>
                      </tr>
                    );
                  })
                )}
              </tbody>
            </table>
          )}
        </div>

        {/* Pagination */}
        <div className="border-t border-gray-200 px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <span className="text-sm text-gray-600">
                Mostrando {filteredActivities.length} de {totalActivities} atividades
              </span>
              <select
                value={pagination.limit}
                onChange={(e) => setPageLimit(Number(e.target.value))}
                className="rounded-md border border-gray-300 px-2 py-1 text-sm focus:border-gray-900 focus:outline-none focus:ring-1 focus:ring-gray-900"
              >
                <option value={5}>5 por pagina</option>
                <option value={10}>10 por pagina</option>
                <option value={25}>25 por pagina</option>
                <option value={50}>50 por pagina</option>
              </select>
            </div>

            {pagination.totalPages > 1 && (
              <div className="flex items-center gap-1">
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => goToPage(1)}
                  disabled={pagination.page === 1}
                  title="Primeira pagina"
                >
                  <ChevronsLeft className="h-4 w-4" />
                </Button>
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => goToPage(pagination.page - 1)}
                  disabled={pagination.page === 1}
                  title="Pagina anterior"
                >
                  <ChevronLeft className="h-4 w-4" />
                </Button>

                <div className="flex items-center gap-1 px-2">
                  {Array.from({ length: Math.min(5, pagination.totalPages) }, (_, i) => {
                    let pageNum: number;
                    if (pagination.totalPages <= 5) {
                      pageNum = i + 1;
                    } else if (pagination.page <= 3) {
                      pageNum = i + 1;
                    } else if (pagination.page >= pagination.totalPages - 2) {
                      pageNum = pagination.totalPages - 4 + i;
                    } else {
                      pageNum = pagination.page - 2 + i;
                    }

                    return (
                      <Button
                        key={pageNum}
                        variant={pagination.page === pageNum ? 'default' : 'ghost'}
                        size="sm"
                        onClick={() => goToPage(pageNum)}
                        className="min-w-[32px]"
                      >
                        {pageNum}
                      </Button>
                    );
                  })}
                </div>

                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => goToPage(pagination.page + 1)}
                  disabled={pagination.page === pagination.totalPages}
                  title="Proxima pagina"
                >
                  <ChevronRight className="h-4 w-4" />
                </Button>
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => goToPage(pagination.totalPages)}
                  disabled={pagination.page === pagination.totalPages}
                  title="Ultima pagina"
                >
                  <ChevronsRight className="h-4 w-4" />
                </Button>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
