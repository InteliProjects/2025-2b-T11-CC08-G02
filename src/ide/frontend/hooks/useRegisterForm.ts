'use client';

import { useRouter } from 'next/navigation';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import {
  registerSchema,
  RegisterFormData,
} from '@/app/register/schema/register.schema';
import { ROUTES } from '@/constants';
import apiClient from '@/services/api';
import { AxiosError } from 'axios';

export function useRegisterForm() {
  const router = useRouter();

  const form = useForm<RegisterFormData>({
    resolver: zodResolver(registerSchema),
    defaultValues: {
      username: '',
      password: '',
      confirmPassword: '',
      role: 1,
    },
  });

  const onSubmit = async (data: RegisterFormData) => {
    try {
      const { confirmPassword, ...registerData } = data;
      await apiClient.post('/api/auth/register', registerData);
      router.push(ROUTES.LOGIN);

    } catch (e) {
      const err = e as AxiosError;
      const message =
        err.response?.status === 400
          ? 'Este nome de usuário já está em uso.'
          : 'Não foi possível realizar o cadastro.';

      form.setError('root', {
        type: 'manual',
        message: message,
      });
    }
  };

  return {
    form,
    onSubmit: form.handleSubmit(onSubmit),
  };
}