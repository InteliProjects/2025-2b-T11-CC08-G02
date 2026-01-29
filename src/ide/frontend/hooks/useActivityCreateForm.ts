'use client';

import { useState, useEffect } from 'react';
import { GripType } from '@/types';
import { useRouter } from 'next/navigation';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { GRIP_TYPE_LABELS, ROUTES, API_URL, API_ENDPOINTS } from '@/constants';
import { generatePhyCode, validateActivityConfig } from '@/lib/phy-code-generator';
import { useLexicalAnalysis } from './useLexicalAnalysis';
import { getAuthHeaders } from '@/utils/auth';

import { 
  createActivitySchema, 
  CreateActivityFormData, 
  ActivityStepFormData
} from '@/app/activities/create/schema/activity.schema';

export function useActivityCreateForm() {
  const router = useRouter();
  const { analyze, isAnalyzing, tokens, error: lexicalError, isSuccess } = useLexicalAnalysis();
  
  const form = useForm<CreateActivityFormData>({
    resolver: zodResolver(createActivitySchema),
    defaultValues: {
      name: '',
      patient_id: undefined as unknown as number,
      steps: [],
    },
  });

  const [selectedStepType, setSelectedStepType] = useState<'grip' | 'hold' | 'release' | 'free_movement' | null>(null);
  const [selectedGripType, setSelectedGripType] = useState<GripType | null>(null);
  const [duration, setDuration] = useState(5);
  const [editableCode, setEditableCode] = useState<string>('');
  const [isUserEditing, setIsUserEditing] = useState(false);

  const generateStepDescription = (
    type: 'grip' | 'hold' | 'release' | 'free_movement',
    grip?: GripType | null,
    dur?: number,
    customDescription?: string
  ): string => {
    if (type === 'grip') return `Agarre com ${grip ? GRIP_TYPE_LABELS[grip] : 'preensão selecionada'}`;
    if (type === 'hold') return `Mantenha por ${dur || 5} segundos`;
    if (type === 'free_movement') return customDescription || 'Execute o movimento livre indicado pelo terapeuta';
    return 'Solte a preensão';
  };

  // Auto-gerar código quando steps mudarem
  const steps = form.watch('steps');
  const activityName = form.watch('name');
  
  useEffect(() => {
    // Só regenerar se não estiver editando manualmente
    if (!isUserEditing && steps.length > 0) {
      regenerateCode();
    }
  }, [steps, activityName, isUserEditing]);

  const addStep = (customDescription?: string) => {
    if (!selectedStepType) return;

    const currentSteps = form.getValues('steps');

    let newStep: ActivityStepFormData;

    if (selectedStepType === 'grip') {
      newStep = {
        id: `step-${Date.now()}`,
        type: 'grip',
        gripType: selectedGripType || 'pinch',
        description: generateStepDescription(selectedStepType, selectedGripType, duration),
        completed: false,
        status: 'success',
      };
    } else if (selectedStepType === 'hold') {
      newStep = {
        id: `step-${Date.now()}`,
        type: 'hold',
        duration: duration,
        description: generateStepDescription(selectedStepType, selectedGripType, duration),
        completed: false,
        status: 'success',
      };
    } else if (selectedStepType === 'free_movement') {
      newStep = {
        id: `step-${Date.now()}`,
        type: 'free_movement',
        description: generateStepDescription(selectedStepType, undefined, undefined, customDescription),
        completed: false,
        status: 'success',
      };
    } else {
      newStep = {
        id: `step-${Date.now()}`,
        type: 'release',
        description: generateStepDescription(selectedStepType, selectedGripType, duration),
        completed: false,
        status: 'success',
      };
    }

    form.setValue('steps', [...currentSteps, newStep]);
    setSelectedStepType(null);
    setSelectedGripType(null);
    setDuration(5);
  };

  const removeStep = (stepId: string) => {
    const currentSteps = form.getValues('steps');
    form.setValue('steps', currentSteps.filter((step) => step.id !== stepId));
  };

  const moveStep = (index: number, direction: 'up' | 'down') => {
    const currentSteps = form.getValues('steps');
    if (direction === 'up' && index === 0) return;
    if (direction === 'down' && index === currentSteps.length - 1) return;

    const newSteps = [...currentSteps];
    const targetIndex = direction === 'up' ? index - 1 : index + 1;
    [newSteps[index], newSteps[targetIndex]] = [newSteps[targetIndex], newSteps[index]];
    form.setValue('steps', newSteps);
  };

  /**
   * Regenera o código Phy automaticamente sem analisar.
   */
  const regenerateCode = () => {
    const formData = form.getValues();
    
    // Validar configuração
    const validation = validateActivityConfig({
      name: formData.name || 'Atividade de Reabilitação',
      patient_name: 'Paciente',
      steps: formData.steps as any[],
    });
    
    if (!validation.valid || formData.steps.length === 0) {
      setEditableCode('');
      return;
    }
    
    // Gerar código Phy
    const code = generatePhyCode({
      name: formData.name || 'Atividade de Reabilitação',
      patient_name: 'Paciente',
      steps: formData.steps as any[],
    });
    
    setEditableCode(code);
    setIsUserEditing(false);
  };

  /**
   * Valida o código editável manualmente.
   */
  const validateCode = async () => {
    if (!editableCode) {
      return null;
    }
    
    const formData = form.getValues();
    const fileName = formData.name ? `${formData.name.replace(/\s+/g, '_')}.phy` : 'codigo.phy';
    const result = await analyze(editableCode, fileName);
    
    return result;
  };
  
  /**
   * Handler para edição manual do código.
   */
  const handleCodeChange = (newCode: string) => {
    setEditableCode(newCode);
    setIsUserEditing(true);
  };

  const onSubmit = async (data: CreateActivityFormData) => {
    try {
      // Usar o código editável
      const codeToSubmit = editableCode;
      
      if (!codeToSubmit) {
        console.error('Nenhum código disponível');
        return;
      }
      
      // Validar código antes de submeter
      const result = await validateCode();
      
      if (result && !result.success) {
        console.error('Código possui erros léxicos:', result.error);
        // Ainda assim, vamos prosseguir mas logar o erro
      }
      
      // Obter therapist ID do usuário atual
      const userStr = localStorage.getItem('user');
      const user = userStr ? JSON.parse(userStr) : null;
      
      // if (!user || !user.id) {
      //   console.error('Usuário não autenticado');
      //   return;
      // }
      
      // Preparar payload para API
      const payload = {
        patient_id: data.patient_id,
        therapist_id: user?.id ?? 1,
        type: data.name || 'Atividade de Reabilitação',
        status: 'pending',
        grip: data.steps.find(s => s.type === 'grip')?.gripType || null,
        date: new Date().toISOString(),
        source_code: codeToSubmit,
        steps: data.steps.map(step => ({
          type: step.type,
          gripType: step.type === 'grip' ? step.gripType : undefined,
          duration: step.type === 'hold' ? step.duration : undefined,
          description: step.description,
        })),
      };
      
      console.log('Criando atividade:', payload);
      
      // Chamar API
      const response = await fetch(`${API_URL}${API_ENDPOINTS.ACTIVITIES.BASE}`, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: JSON.stringify(payload),
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Erro ao criar atividade');
      }
      
      const createdActivity = await response.json();
      console.log('Atividade criada com sucesso:', createdActivity);
      
      // Redirecionar para detalhes da atividade
      router.push(`${ROUTES.ACTIVITIES}`);
    } catch (error) {
      console.error('Erro ao criar atividade:', error);
      // TODO: Mostrar mensagem de erro para o usuário
    }
  };

  return {
    form,
    onSubmit: form.handleSubmit(onSubmit),
    selectedStepType,
    setSelectedStepType,
    selectedGripType,
    setSelectedGripType,
    duration,
    setDuration,
    addStep,
    removeStep,
    moveStep,
    // Código editável
    editableCode,
    handleCodeChange,
    validateCode,
    // Estado da análise léxica
    isAnalyzingCode: isAnalyzing,
    lexicalTokens: tokens,
    lexicalError,
    isCodeValid: isSuccess,
  };
}
