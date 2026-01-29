'use client';

import { useState } from 'react'; // <--- Importar o useState
import { useRouter } from 'next/navigation';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { loginSchema, LoginFormData } from '@/app/login/schema/login.schema';
import { ROUTES } from '@/constants';
import { saveAuth } from '@/utils';
import apiClient from '@/services/api';
import { User } from '@/types';
import { AxiosError } from 'axios';

type TokenResponse = {
  access_token: string;
  token_type: string;
};

export function useLoginForm() {
  const router = useRouter();
  const [error, setError] = useState<string | null>(null);

  const form = useForm<LoginFormData>({
    resolver: zodResolver(loginSchema),
    defaultValues: {
      username: '',
      password: '',
    },
  });

  const onSubmit = async (data: LoginFormData) => {
    setError(null);
    try {
      const { data: tokenData } = await apiClient.post<TokenResponse>(
        '/api/auth/login',
        data
      );

      const { access_token } = tokenData;

      const { data: userData } = await apiClient.get<User>('/api/users/me', {
        headers: {
          Authorization: `Bearer ${access_token}`,
        },
      });

      saveAuth(access_token, userData);
      router.push(ROUTES.ACTIVITIES);
      
    } catch (e) {
      const err = e as AxiosError;
      const message =
        err.response?.status === 401
          ? 'Usuário ou senha incorretos.'
          : 'Não foi possível realizar o login. Tente novamente.';
      
      setError(message);
    }
  };

  return {
    form,
    error,
    onSubmit: form.handleSubmit(onSubmit),
  };
}