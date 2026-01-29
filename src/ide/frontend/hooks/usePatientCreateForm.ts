'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { AxiosError } from 'axios';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { useQueryClient } from '@tanstack/react-query';
import { ROUTES } from '@/constants';
import type { ApiError } from '@/types';
import { createPatientSchema, CreatePatientFormData } from '@/app/patients/create/schema/patient.schema';
import { createPatient } from '@/services/patients';

export function usePatientCreateForm() {
  const router = useRouter();
  const queryClient = useQueryClient();
  const [error, setError] = useState<string | null>(null);
  const form = useForm<CreatePatientFormData>({
    resolver: zodResolver(createPatientSchema),
    defaultValues: {
      username: '',
      clinic: '',
      email: '',
      phone: '',
      gender: '',
      dominantHand: '',
      notes: '',
      address: '',
      referralSource: '',
    },
  });

  const onSubmit = async (data: CreatePatientFormData) => {
    setError(null);
    try {
      await createPatient(data);
      queryClient.invalidateQueries({ queryKey: ['patientsList'] });
      router.push(ROUTES.PATIENTS);
    } catch (err) {
      const axiosError = err as AxiosError<ApiError>;
      const detail = axiosError.response?.data?.detail;
      setError(detail || 'Não foi possível criar o paciente. Tente novamente.');
    }
  };

  return {
    form,
    onSubmit: form.handleSubmit(onSubmit),
    error,
  };
}
