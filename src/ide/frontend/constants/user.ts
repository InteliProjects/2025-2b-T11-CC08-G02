export const USER_ROLES = {
  THERAPIST: 1,
  PATIENT: 2,
} as const;

export const USER_ROLE_LABELS = {
  [USER_ROLES.THERAPIST]: 'Terapeuta',
  [USER_ROLES.PATIENT]: 'Paciente',
} as const;
