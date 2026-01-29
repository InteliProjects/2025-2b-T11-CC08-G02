import { z } from 'zod';
import type { PatientUpdate } from '@/types';

export const editPatientSchema = z.object({
  username: z
    .string()
    .min(2, 'O nome deve ter pelo menos 2 caracteres')
    .max(100, 'O nome deve ter no máximo 100 caracteres'),
  clinic: z.string().max(100, 'O nome da clínica deve ter no máximo 100 caracteres'),
  email: z.email('Email inválido'),
  phone: z.string().max(20, 'Telefone inválido'),
  gender: z.string().min(1, 'Selecione o gênero'),
  dominantHand: z.string().min(1, 'Selecione a mão dominante'),
  notes: z.string().max(1000, 'As observações devem ter no máximo 1000 caracteres'),
}) satisfies z.ZodType<PatientUpdate>;

export type EditPatientFormData = z.infer<typeof editPatientSchema>;
