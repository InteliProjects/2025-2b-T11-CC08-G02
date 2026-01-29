export const ACTIVITY_STATUS = {
  PENDING: 'pending',
  IN_PROGRESS: 'in_progress',
  COMPLETED: 'completed',
  CANCELLED: 'cancelled',
} as const;

export const RESULT_STATUS = {
  SUCCESS: 'success',
  PARTIAL: 'partial',
  FAILED: 'failed',
  PENDING: 'pending',
} as const;

export const STRENGTH_LEVELS = {
  WEAK: 'weak',
  MODERATE: 'moderate',
  STRONG: 'strong',
} as const;

export const GRIP_TYPES = {
  PINCH: 'pinch',
  POWER: 'power',
  LATERAL: 'lateral',
  PALMAR: 'palmar',
  TRIPOD: 'tripod',
  PULP: 'pulp',
} as const;

export const STEP_TYPES = {
  GRIP: 'grip',
  HOLD: 'hold',
  RELEASE: 'release',
  FREE_MOVEMENT: 'free_movement',
} as const;

export const STEP_TYPE_LABELS = {
  [STEP_TYPES.GRIP]: 'Preensao',
  [STEP_TYPES.HOLD]: 'Manter',
  [STEP_TYPES.RELEASE]: 'Soltar',
  [STEP_TYPES.FREE_MOVEMENT]: 'Movimento Livre',
} as const;

export const ACTIVITY_STATUS_LABELS = {
  [ACTIVITY_STATUS.PENDING]: 'Pendente',
  [ACTIVITY_STATUS.IN_PROGRESS]: 'Em Andamento',
  [ACTIVITY_STATUS.COMPLETED]: 'Concluída',
  [ACTIVITY_STATUS.CANCELLED]: 'Cancelada',
} as const;

export const RESULT_STATUS_LABELS = {
  [RESULT_STATUS.SUCCESS]: 'Sucesso',
  [RESULT_STATUS.PARTIAL]: 'Parcial',
  [RESULT_STATUS.FAILED]: 'Falhou',
  [RESULT_STATUS.PENDING]: 'Pendente',
} as const;

export const STRENGTH_LEVEL_LABELS = {
  [STRENGTH_LEVELS.WEAK]: 'Fraco',
  [STRENGTH_LEVELS.MODERATE]: 'Moderado',
  [STRENGTH_LEVELS.STRONG]: 'Forte',
} as const;

export const GRIP_TYPE_LABELS = {
  [GRIP_TYPES.PINCH]: 'Pinça',
  [GRIP_TYPES.POWER]: 'Força',
  [GRIP_TYPES.LATERAL]: 'Lateral',
  [GRIP_TYPES.PALMAR]: 'Palmar',
  [GRIP_TYPES.TRIPOD]: 'Tripé',
  [GRIP_TYPES.PULP]: 'Polpa',
} as const;
