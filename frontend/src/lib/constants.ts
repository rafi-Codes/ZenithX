export const APP_NAME = 'ZenithX';
export const APP_DESCRIPTION = 'Peer Tutoring Marketplace';

export const USER_ROLES = {
  STUDENT: 'student',
  TUTOR: 'tutor',
  ADMIN: 'admin',
} as const;

export const BOOKING_STATUS = {
  PENDING: 'pending',
  CONFIRMED: 'confirmed',
  COMPLETED: 'completed',
  CANCELLED: 'cancelled',
  NO_SHOW: 'no_show',
} as const;

export const SESSION_FORMAT = {
  ONLINE: 'online',
  IN_PERSON: 'in_person',
  BOTH: 'both',
} as const;

export const PROFICIENCY_LEVELS = {
  BEGINNER: 'beginner',
  INTERMEDIATE: 'intermediate',
  ADVANCED: 'advanced',
  EXPERT: 'expert',
} as const;
