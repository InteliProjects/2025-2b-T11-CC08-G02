'use client';

import type { Patient, PatientCreate } from '@/types';
import apiClient from './api';
import { getToken } from '@/utils';

export async function createPatient(payload: PatientCreate): Promise<Patient> {
  const token = getToken();

  const response = await apiClient.post<Patient>('/api/patients', payload, {
    headers: token
      ? {
          Authorization: `Bearer ${token}`,
        }
      : undefined,
  });

  return response.data;
}
