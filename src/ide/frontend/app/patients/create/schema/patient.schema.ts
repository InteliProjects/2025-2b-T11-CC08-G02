import { z } from 'zod';
import type { PatientCreate } from '@/types';

export const createPatientSchema = z.object({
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
  address: z
    .string()
    .min(5, 'O endereço deve ter pelo menos 5 caracteres')
    .max(1000, 'O endereço deve ter no máximo 1000 caracteres'),
  referralSource: z
    .string()
    .min(2, 'A indicação deve ter pelo menos 2 caracteres')
    .max(255, 'A indicação deve ter no máximo 255 caracteres'),
}) satisfies z.ZodType<PatientCreate>;

export type CreatePatientFormData = z.infer<typeof createPatientSchema>;
