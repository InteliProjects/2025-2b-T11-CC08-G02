import { z } from 'zod';
import type { ActivityCreate, ActivityStep } from '@/types';

export const activityStepSchema = z.discriminatedUnion('type', [
  z.object({
    id: z.string(),
    type: z.literal('grip'),
    gripType: z.enum(['pinch', 'power', 'lateral', 'palmar', 'tripod', 'pulp']),
    description: z.string(),
    completed: z.boolean(),
    status: z.enum(['success', 'partial', 'failed', 'pending']),
  }),
  z.object({
    id: z.string(),
    type: z.literal('hold'),
    duration: z.number().min(1).max(60),
    description: z.string(),
    completed: z.boolean(),
    status: z.enum(['success', 'partial', 'failed', 'pending']),
  }),
  z.object({
    id: z.string(),
    type: z.literal('release'),
    description: z.string(),
    completed: z.boolean(),
    status: z.enum(['success', 'partial', 'failed', 'pending']),
  }),
  z.object({
    id: z.string(),
    type: z.literal('free_movement'),
    description: z.string(),
    completed: z.boolean(),
    status: z.enum(['success', 'partial', 'failed', 'pending']),
  }),
]) satisfies z.ZodType<ActivityStep>;

export const createActivitySchema = z.object({
  name: z.string().min(1, 'O nome da atividade é obrigatório').max(100, 'O nome deve ter no máximo 100 caracteres'),
  patient_id: z
    .number({ error: 'Selecione uma paciente' })
    .int({ message: 'Paciente inválida' })
    .positive({ message: 'Paciente inválida' }),
  steps: z.array(activityStepSchema).min(1, 'Adicione pelo menos um passo à atividade'),
}) satisfies z.ZodType<ActivityCreate>;

export type ActivityStepFormData = z.infer<typeof activityStepSchema>;
export type CreateActivityFormData = z.infer<typeof createActivitySchema>;
