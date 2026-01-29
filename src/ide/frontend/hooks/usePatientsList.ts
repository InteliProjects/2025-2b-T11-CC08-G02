'use client';

import { useState, useMemo, useCallback } from 'react';
import { useRouter } from 'next/navigation';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { ROUTES } from '@/constants';
import { Patient, PatientList } from '@/types';
import { getPatients, deletePatient } from '@/services/api';

export interface PaginationState {
  page: number;
  limit: number;
  total: number;
  totalPages: number;
}

export function usePatientsList(initialLimit = 10) {
  const router = useRouter();
  const queryClient = useQueryClient();
  const [searchTerm, setSearchTerm] = useState('');
  const [pagination, setPagination] = useState<PaginationState>({
    page: 1,
    limit: initialLimit,
    total: 0,
    totalPages: 0,
  });

  const skip = (pagination.page - 1) * pagination.limit;

  const {
    data: patientData,
    isLoading,
    isError,
    refetch,
  } = useQuery<PatientList, Error>({
    queryKey: ['patientsList', pagination.page, pagination.limit],
    queryFn: async () => {
      const data = await getPatients(skip, pagination.limit);
      // Update pagination with total from response
      setPagination((prev) => ({
        ...prev,
        total: data.total || 0,
        totalPages: Math.ceil((data.total || 0) / prev.limit),
      }));
      return data;
    },
    placeholderData: (previousData) => previousData,
  });

  const filteredPatients = useMemo(() => {
    const patients = patientData?.patients || [];
    if (!searchTerm) {
      return patients;
    }

    return patients.filter((patient: Patient) =>
      patient.username.toLowerCase().includes(searchTerm.toLowerCase()) ||
      (patient.clinic &&
        patient.clinic.toLowerCase().includes(searchTerm.toLowerCase()))
    );
  }, [patientData?.patients, searchTerm]);

  const deleteMutation = useMutation({
    mutationFn: deletePatient,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['patientsList'] });
      refetch();
    },
    onError: (error: Error) => {
      console.error('Erro ao deletar paciente:', error.message);
    },
  });

  const handleEdit = (patientId: number) => {
    router.push(ROUTES.PATIENT_EDIT(patientId));
  };

  const handleDelete = (patientId: number) => {
    if (window.confirm('Tem certeza que deseja deletar este paciente?')) {
      deleteMutation.mutate(patientId);
    }
  };

  const handleRowClick = (patientId: number) => {
    router.push(ROUTES.PATIENT_EDIT(patientId));
  };

  // Pagination handlers
  const goToPage = useCallback((newPage: number) => {
    if (newPage >= 1 && newPage <= pagination.totalPages) {
      setPagination((prev) => ({ ...prev, page: newPage }));
    }
  }, [pagination.totalPages]);

  const setPageLimit = useCallback((newLimit: number) => {
    setPagination((prev) => ({
      ...prev,
      page: 1,
      limit: newLimit,
      totalPages: Math.ceil(prev.total / newLimit),
    }));
  }, []);

  return {
    searchTerm,
    setSearchTerm,
    filteredPatients,
    totalPatients: pagination.total,
    isLoading,
    isError,
    handleEdit,
    handleDelete,
    handleRowClick,
    pagination,
    goToPage,
    setPageLimit,
    refresh: refetch,
  };
}
