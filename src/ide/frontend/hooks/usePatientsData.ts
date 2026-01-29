'use client';

import { useState, useEffect } from 'react';
import { Patient } from '@/types';
import { API_URL, API_ENDPOINTS } from '@/constants';
import { getAuthHeaders } from '@/utils/auth';

export function usePatientsData() {
  const [patients, setPatients] = useState<Patient[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchPatients();
  }, []);

  const fetchPatients = async () => {
    setIsLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_URL}${API_ENDPOINTS.PATIENTS.BASE}?limit=100`, {
        headers: getAuthHeaders(),
      });

      if (!response.ok) {
        throw new Error('Erro ao carregar pacientes');
      }

      const data = await response.json();
      
      // API retorna { total: number, patients: Patient[] }
      setPatients(data.patients || []);
      setIsLoading(false);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Erro desconhecido');
      setIsLoading(false);
      // Fallback para array vazio em caso de erro
      setPatients([]);
    }
  };

  return {
    patients,
    isLoading,
    error,
    refetch: fetchPatients,
  };
}
