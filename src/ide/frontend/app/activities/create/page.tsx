'use client';

import { Button } from '@/components/ui/button';
import { Hand, Timer, CheckCircle2, AlertCircle, Power, Move } from 'lucide-react';
import { GRIP_TYPES, GRIP_TYPE_LABELS, STEP_TYPE_LABELS } from '@/constants';
import { useActivityCreateForm } from '@/hooks';
import { Patient } from '@/types';

import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';

import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';

const mockGripTypes = [
  GRIP_TYPES.PINCH,
  GRIP_TYPES.POWER,
  GRIP_TYPES.LATERAL,
  GRIP_TYPES.PALMAR,
  GRIP_TYPES.TRIPOD,
  GRIP_TYPES.PULP,
];

export default function CreateActivityPage() {
  const {
    form,
    onSubmit,
    selectedStepType,
    setSelectedStepType,
    selectedGripType,
    setSelectedGripType,
    duration,
    setDuration,
    addStep,
    removeStep,
    moveStep,
    editableCode,
    handleCodeChange,
    validateCode,
    isAnalyzingCode,
    lexicalTokens,
    lexicalError,
    isCodeValid,
  } = useActivityCreateForm();

  const steps = form.watch('steps');
  const activityName = form.watch('name');

  // Mock de pacientes (poderia vir de API futuramente)
  const mockPatients: Patient[] = [
    { id: 1, username: 'Roberto Ferreira', clinic: 'Clínica Central', email: 'roberto@example.com', phone: '(11) 99999-9999', gender: 'male', dominantHand: 'right', notes: 'Paciente com boa evolução', created_at: '', updated_at: '' },
    { id: 2, username: 'Maria Silva', clinic: 'Clínica Norte', email: 'maria@example.com', phone: '(11) 99999-9999', gender: 'female', dominantHand: 'left', notes: 'Paciente com boa evolução', created_at: '', updated_at: '' },
    { id: 3, username: 'João Santos', clinic: 'Clínica Sul', email: 'joao@example.com', phone: '(11) 99999-9999', gender: 'male', dominantHand: 'left', notes: 'Paciente com boa evolução', created_at: '', updated_at: '' },
    { id: 4, username: 'Ana Costa', clinic: 'Clínica Central', email: 'ana@example.com', phone: '(11) 99999-9999', gender: 'female', dominantHand: 'right', notes: 'Paciente com boa evolução', created_at: '', updated_at: '' },
  ];

  return (
    <div className="container mx-auto p-8">
      <div className="mb-8">
        <h1 className="text-3xl font-semibold text-gray-900">Criar Atividade</h1>
        <p className="mt-2 text-sm text-gray-600">
          Monte uma atividade selecionando ações e adicionando-as à sequência
        </p>
      </div>

      <Form {...form}>
        <form onSubmit={onSubmit} className="space-y-8">
          <div className="grid grid-cols-1 gap-8 lg:grid-cols-3">
            <div className="lg:col-span-2 space-y-6">
              <div className="rounded-lg border border-gray-200 bg-white p-6 shadow-sm">
                {/* Nome e Paciente */}
                <FormField
                  control={form.control}
                  name="name"
                  render={({ field, fieldState }) => (
                    <FormItem>
                      <FormLabel>Nome da Atividade</FormLabel>
                      <FormControl>
                        <input
                          type="text"
                          placeholder="Digite o nome da atividade"
                          className={`mt-2 w-full rounded-lg border px-4 py-2.5 text-sm text-gray-900 placeholder:text-gray-400 focus:outline-none focus:ring-1 ${
                            fieldState.error
                              ? 'border-red-300 focus:border-red-500 focus:ring-red-500'
                              : 'border-gray-300 focus:border-gray-900 focus:ring-gray-900'
                          }`}
                          {...field}
                        />
                      </FormControl>
                      <FormMessage />
                    </FormItem>
                  )}
                />
                <div className="mt-6">
                  <FormField
                    control={form.control}
                    name="patient_id"
                    render={({ field, fieldState }) => (
                      <FormItem>
                        <FormLabel>Paciente</FormLabel>
                        <Select
                          value={field.value?.toString() ?? ''}
                          onValueChange={(value) => field.onChange(value ? Number(value) : undefined)}
                        >
                          <FormControl>
                            <SelectTrigger
                              className={`mt-2 w-full ${
                                fieldState.error
                                  ? 'border-red-300 focus:border-red-500 focus:ring-red-500'
                                  : 'border-gray-300 focus:border-gray-900 focus:ring-gray-900'
                              }`}
                            >
                              <SelectValue placeholder="Selecione uma paciente" />
                            </SelectTrigger>
                          </FormControl>
                          <SelectContent>
                            {mockPatients.map((p) => (
                              <SelectItem key={p.id} value={p.id.toString()}>
                                {p.username} {p.clinic ? `— ${p.clinic}` : ''}
                              </SelectItem>
                            ))}
                          </SelectContent>
                        </Select>
                        <FormMessage />
                      </FormItem>
                    )}
                  />
                </div>
              </div>

              <div className="rounded-lg border border-gray-200 bg-white p-6 shadow-sm">
                <h2 className="mb-4 text-lg font-semibold text-gray-900">Passos da Atividade</h2>
                {steps.length === 0 ? (
                  <div className="py-12 text-center">
                    <p className="text-sm text-gray-500">
                      Nenhum passo adicionado ainda. Adicione passos usando os controles ao lado.
                    </p>
                  </div>
                ) : (
                  <div className="space-y-3">
                    {steps.map((step, index) => (
                      <div
                        key={step.id}
                        className="flex items-center justify-between rounded-lg border border-gray-200 bg-gray-50 p-4 transition-colors hover:bg-gray-100"
                      >
                        <div className="flex items-center gap-4">
                          <span className="flex h-8 w-8 items-center justify-center rounded-full bg-gray-900 text-sm font-medium text-white">
                            {index + 1}
                          </span>
                          <div>
                            <p className="font-medium text-gray-900">{step.description}</p>
                            <p className="mt-0.5 text-xs text-gray-500 capitalize">{step.type}</p>
                          </div>
                        </div>
                        <div className="flex items-center gap-2">
                          <Button
                            variant="outline"
                            size="sm"
                            type="button"
                            onClick={() => moveStep(index, 'up')}
                            disabled={index === 0}
                            className="h-8 w-8 p-0"
                          >
                            ↑
                          </Button>
                          <Button
                            variant="outline"
                            size="sm"
                            type="button"
                            onClick={() => moveStep(index, 'down')}
                            disabled={index === steps.length - 1}
                            className="h-8 w-8 p-0"
                          >
                            ↓
                          </Button>
                          <Button
                            variant="outline"
                            size="sm"
                            type="button"
                            onClick={() => removeStep(step.id)}
                            className="h-8 px-3 text-xs"
                          >
                            Remover
                          </Button>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
                <FormField
                  control={form.control}
                  name="steps"
                  render={() => (
                    <FormItem>
                      <FormMessage />
                    </FormItem>
                  )}
                />
              </div>

              {/* Botão Validar Código */}
              {steps.length > 0 && activityName && (
                <div className="flex justify-end gap-3">
                  <Button
                    type="button"
                    variant="outline"
                    onClick={async () => {
                      await validateCode();
                    }}
                    disabled={isAnalyzingCode || !editableCode}
                  >
                    {isAnalyzingCode ? (
                      <><Timer className="mr-2 h-4 w-4 animate-spin" /> Validando...</>
                    ) : (
                      <><CheckCircle2 className="mr-2 h-4 w-4" /> Validar Código</>
                    )}
                  </Button>
                  <Button type="submit" disabled={form.formState.isSubmitting}>
                    {form.formState.isSubmitting ? 'Criando...' : 'Criar Atividade'}
                  </Button>
                </div>
              )}

              {/* Seção Código Phy - Sempre Visível */}
              {steps.length > 0 && (
                <div className="rounded-lg border border-gray-200 bg-white shadow-sm">
                  <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 bg-gray-50">
                    <div className="flex items-center gap-3">
                      <h3 className="text-sm font-semibold text-gray-900">Código Phy</h3>
                      {isCodeValid && (
                        <CheckCircle2 className="h-4 w-4 text-green-600" />
                      )}
                      {lexicalError && (
                        <AlertCircle className="h-4 w-4 text-red-600" />
                      )}
                      <span className="text-xs text-gray-500">
                        {editableCode?.split('\n').length || 0} linhas
                      </span>
                    </div>
                  </div>

                  {/* Editor de código */}
                  <div className="p-6 space-y-4">
                    <div>
                      <div className="flex items-center justify-between mb-2">
                        <h4 className="text-xs font-semibold text-gray-700">
                          Editor (gerado automaticamente, editável)
                        </h4>
                        <div className="flex items-center gap-2 text-xs text-gray-500">
                          {isCodeValid && (
                            <span className="flex items-center gap-1 text-green-600 font-medium">
                              <CheckCircle2 className="h-3 w-3" /> Código válido
                            </span>
                          )}
                          {lexicalError && (
                            <span className="flex items-center gap-1 text-red-600 font-medium">
                              <AlertCircle className="h-3 w-3" /> Erro léxico
                            </span>
                          )}
                        </div>
                      </div>
                      <textarea
                        value={editableCode}
                        onChange={(e) => handleCodeChange(e.target.value)}
                        className="w-full h-96 overflow-auto rounded-lg border border-gray-300 bg-gray-900 p-4 text-sm text-green-400 font-mono focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
                        placeholder="// Adicione passos à atividade para gerar o código..."
                        spellCheck={false}
                      />
                    </div>

                    {/* Erro léxico */}
                    {lexicalError && (
                      <div className="rounded-lg bg-red-50 border border-red-200 p-4">
                        <div className="flex items-start gap-3">
                          <AlertCircle className="h-5 w-5 text-red-600 shrink-0 mt-0.5" />
                          <div>
                            <h4 className="text-sm font-semibold text-red-900 mb-1">
                              Erro Léxico Detectado
                            </h4>
                            <p className="text-sm text-red-700 font-mono">{lexicalError}</p>
                          </div>
                        </div>
                      </div>
                    )}

                    {/* Tabela de tokens - TODOS os tokens */}
                    {isCodeValid && lexicalTokens && lexicalTokens.length > 0 && (
                      <div>
                        <h4 className="text-xs font-semibold text-gray-700 mb-3">
                          Análise Léxica: {lexicalTokens.length} tokens identificados
                        </h4>
                        <div className="max-h-96 overflow-y-auto rounded-lg border border-gray-200">
                          <table className="w-full text-xs">
                            <thead className="sticky top-0 bg-gray-100 border-b border-gray-200">
                              <tr>
                                <th className="px-4 py-2.5 text-left font-semibold text-gray-700">#</th>
                                <th className="px-4 py-2.5 text-left font-semibold text-gray-700">Tipo</th>
                                <th className="px-4 py-2.5 text-left font-semibold text-gray-700">Valor</th>
                                <th className="px-4 py-2.5 text-left font-semibold text-gray-700">Linha</th>
                              </tr>
                            </thead>
                            <tbody className="divide-y divide-gray-100 bg-white">
                              {lexicalTokens.map((token, idx) => (
                                <tr key={idx} className="hover:bg-gray-50 transition-colors">
                                  <td className="px-4 py-2 text-gray-500">{idx + 1}</td>
                                  <td className="px-4 py-2 font-mono text-blue-600 font-medium">
                                    {token.tipo}
                                  </td>
                                  <td className="px-4 py-2 font-mono text-gray-900">
                                    {typeof token.valor === 'string'
                                      ? `"${token.valor}"`
                                      : token.valor}
                                  </td>
                                  <td className="px-4 py-2 text-gray-600">{token.linha}</td>
                                </tr>
                              ))}
                            </tbody>
                          </table>
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              )}
            </div>

            <div className="space-y-6">
              <div className="rounded-lg border border-gray-200 bg-white p-6 shadow-sm">
                <h2 className="mb-4 text-lg font-semibold text-gray-900">Adicionar Passo</h2>

                <div className="space-y-6">
                  <div>
                    <label className="mb-3 block text-sm font-medium text-gray-900">
                      Tipo de Passo
                    </label>
                    <div className="space-y-2">
                      <Button
                        type="button"
                        variant={selectedStepType === 'grip' ? 'default' : 'outline'}
                        className="w-full justify-start"
                        onClick={() => setSelectedStepType('grip')}
                      >
                        <Hand className="mr-2 h-4 w-4" />
                        Agarrar
                      </Button>
                      <Button
                        type="button"
                        variant={selectedStepType === 'hold' ? 'default' : 'outline'}
                        className="w-full justify-start"
                        onClick={() => setSelectedStepType('hold')}
                      >
                        <Timer className="mr-2 h-4 w-4" />
                        Manter
                      </Button>
                      <Button
                        type="button"
                        variant={selectedStepType === 'release' ? 'default' : 'outline'}
                        className="w-full justify-start"
                        onClick={() => setSelectedStepType('release')}
                      >
                        <Power className="mr-2 h-4 w-4" />
                        Soltar
                      </Button>
                      <Button
                        type="button"
                        variant={selectedStepType === 'free_movement' ? 'default' : 'outline'}
                        className="w-full justify-start"
                        onClick={() => setSelectedStepType('free_movement')}
                      >
                        <Move className="mr-2 h-4 w-4" />
                        Movimento Livre
                      </Button>
                    </div>
                  </div>

                  {selectedStepType === 'grip' && (
                    <div>
                      <label className="mb-3 block text-sm font-medium text-gray-900">
                        Tipo de Preensão
                      </label>
                      <div className="grid grid-cols-2 gap-2">
                        {mockGripTypes.map((grip) => (
                          <Button
                            key={grip}
                            type="button"
                            variant={selectedGripType === grip ? 'default' : 'outline'}
                            size="sm"
                            onClick={() => setSelectedGripType(grip)}
                            className="text-xs"
                          >
                            {GRIP_TYPE_LABELS[grip]}
                          </Button>
                        ))}
                      </div>
                    </div>
                  )}

                  {selectedStepType === 'hold' && (
                    <div>
                      <label htmlFor="duration-input" className="mb-3 block text-sm font-medium text-gray-900">
                        Duração (segundos)
                      </label>
                      <input
                        id="duration-input"
                        type="number"
                        min="1"
                        max="60"
                        value={duration}
                        onChange={(e) => setDuration(Number(e.target.value))}
                        className="w-full rounded-lg border border-gray-300 px-4 py-2.5 text-sm text-gray-900 focus:border-gray-900 focus:outline-none focus:ring-1 focus:ring-gray-900"
                      />
                    </div>
                  )}

                  {selectedStepType === 'free_movement' && (
                    <div>
                      <label htmlFor="free-movement-desc" className="mb-3 block text-sm font-medium text-gray-900">
                        Descrição do Movimento
                      </label>
                      <textarea
                        id="free-movement-desc"
                        placeholder="Ex: Movimente os dedos livremente, abrindo e fechando a mão"
                        className="w-full rounded-lg border border-gray-300 px-4 py-2.5 text-sm text-gray-900 focus:border-gray-900 focus:outline-none focus:ring-1 focus:ring-gray-900 resize-none"
                        rows={3}
                      />
                      <p className="mt-2 text-xs text-gray-500">
                        Descreva o movimento que o paciente deve realizar livremente
                      </p>
                    </div>
                  )}

                  <Button
                    type="button"
                    className="w-full"
                    onClick={() => {
                      if (selectedStepType === 'free_movement') {
                        const descInput = document.getElementById('free-movement-desc') as HTMLTextAreaElement;
                        addStep(descInput?.value || undefined);
                        if (descInput) descInput.value = '';
                      } else {
                        addStep();
                      }
                    }}
                    disabled={!selectedStepType || (selectedStepType === 'grip' && !selectedGripType)}
                  >
                    Adicionar Passo
                  </Button>
                </div>
              </div>

              <div className="rounded-lg border border-gray-200 bg-white p-6 shadow-sm">
                <h3 className="mb-4 text-sm font-semibold text-gray-900">Resumo da Atividade</h3>
                <div className="space-y-3 text-sm">
                  <div className="flex justify-between">
                    <span className="text-gray-600">Paciente Selecionada:</span>
                    <span className="font-medium text-gray-900">
                      {(() => {
                        const pid = form.watch('patient_id');
                        const p = mockPatients.find((mp) => mp.id === pid);
                        return p ? p.username : '-';
                      })()}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Total de Passos:</span>
                    <span className="font-medium text-gray-900">{steps.length}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Passos de Agarrar:</span>
                    <span className="font-medium text-gray-900">
                      {steps.filter((s) => s.type === 'grip').length}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Passos de Manter:</span>
                    <span className="font-medium text-gray-900">
                      {steps.filter((s) => s.type === 'hold').length}
                    </span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Movimentos Livres:</span>
                    <span className="font-medium text-gray-900">
                      {steps.filter((s) => s.type === 'free_movement').length}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </form>
      </Form>
    </div>
  );
}
