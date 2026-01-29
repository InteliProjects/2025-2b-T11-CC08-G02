'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { editPatientSchema, EditPatientFormData } from '@/app/patients/[id]/edit/schema/patient-edit.schema';
import { ROUTES } from '@/constants';
import { Patient } from '@/types';

// Mock patient data - In production, this would come from an API
const mockPatientData: Patient = {
  id: 1,
  username: 'Roberto Ferreira',
  clinic: 'Clínica Central',
  email: 'roberto@example.com',
  phone: '(11) 99999-9999',
  gender: 'male',
  dominantHand: 'right',
  notes: 'Paciente com boa evolução',
  address: 'Rua das Flores, 123 - São Paulo/SP',
  referralSource: 'Dr. Almeida',
  created_at: '2025-10-15T10:30:00',
  updated_at: '2025-10-28T14:20:00',
};

export function usePatientEditForm(patientId: number) {
  const router = useRouter();

  const form = useForm<EditPatientFormData>({
    resolver: zodResolver(editPatientSchema),
    defaultValues: {
      username: '',
      clinic: '',
      email: '',
      phone: '',
      gender: '',
      dominantHand: '',
      notes: '',
    },
  });

  useEffect(() => {
    const loadPatientData = async () => {
      await new Promise((r) => setTimeout(r, 300));
      const patientData = mockPatientData;
      form.reset({
        username: patientData.username,
        clinic: patientData.clinic,
        email: patientData.email,
        phone: patientData.phone,
        gender: patientData.gender,
        dominantHand: patientData.dominantHand,
        notes: patientData.notes,
      });
    };
    loadPatientData();
  }, [patientId, form]);

  const onSubmit = async (data: EditPatientFormData) => {
    console.log('Atualizar paciente:', patientId, data);
    await new Promise((r) => setTimeout(r, 500));
    router.push(ROUTES.PATIENTS);
  };

  return {
    form,
    onSubmit: form.handleSubmit(onSubmit),
  };
}
