import { z } from 'zod';

export const registerSchema = z
  .object({
    username: z.string().min(1, 'Informe um usuário'),
    password: z.string().min(6, 'A senha deve ter no mínimo 6 caracteres'),
    confirmPassword: z.string().min(6, 'Confirme sua senha'),
    role: z.number().int().positive(),
  })
  .refine((vals) => vals.password === vals.confirmPassword, {
    message: 'As senhas devem coincidir',
    path: ['confirmPassword'],
  });

export type RegisterFormData = z.infer<typeof registerSchema>;
