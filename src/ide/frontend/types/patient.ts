export interface Patient {
  id: number;
  username: string;
  clinic: string | null;
  email: string;
  phone: string;
  gender: string;
  dominantHand: string;
  notes: string;
  address: string;
  referralSource: string;
  created_at: string;
  updated_at: string;
}

export interface PatientList {
  total: number;
  patients: Patient[];
}

export interface PatientCreate {
  username: string;
  clinic?: string | null;
  email: string;
  phone: string;
  gender: string;
  dominantHand: string;
  notes: string;
  address: string;
  referralSource: string;
}

export interface PatientUpdate {
  username?: string;
  clinic?: string | null;
  email?: string;
  phone?: string;
  gender?: string;
  dominantHand?: string;
  notes?: string;
  address?: string;
  referralSource?: string;
}
