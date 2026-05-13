export interface User {
  id: string;
  email: string;
  first_name: string;
  last_name: string;
  display_name?: string;
  profile_photo_url?: string;
  role: 'student' | 'tutor' | 'admin';
  is_email_verified: boolean;
  created_at: string;
}

export interface TutorProfile {
  id: string;
  user_id: string;
  bio?: string;
  university?: string;
  degree?: string;
  graduation_year?: number;
  hourly_rate_cents: number;
  session_format: 'online' | 'in_person' | 'both';
  video_intro_url?: string;
  languages: string[];
  is_approved: boolean;
  total_sessions: number;
  average_rating?: number;
  created_at: string;
  user?: User;
  subjects?: TutorSubject[];
  time_slots?: TimeSlot[];
}

export interface Subject {
  id: string;
  name: string;
  category: string;
  description?: string;
  created_at: string;
}

export interface TutorSubject {
  id: string;
  tutor_profile_id: string;
  subject_id: string;
  subject_name?: string;
  proficiency_level: 'beginner' | 'intermediate' | 'advanced' | 'expert';
  created_at: string;
}

export interface TimeSlot {
  id: string;
  tutor_profile_id: string;
  day_of_week: number;
  start_time: string;
  end_time: string;
  is_available: boolean;
  timezone: string;
  created_at: string;
}

export interface Booking {
  id: string;
  student_id: string;
  tutor_profile_id: string;
  time_slot_id: string;
  scheduled_date: string;
  scheduled_time: string;
  duration_minutes: number;
  status: 'pending' | 'confirmed' | 'completed' | 'cancelled' | 'no_show';
  session_format: 'online' | 'in_person';
  meeting_link?: string;
  location?: string;
  notes?: string;
  cancellation_reason?: string;
  cancelled_at?: string;
  cancelled_by?: string;
  created_at: string;
  tutor?: User;
  student?: User;
}

export interface Review {
  id: string;
  booking_id: string;
  tutor_profile_id: string;
  student_id: string;
  rating: number;
  comment?: string;
  created_at: string;
  student_name?: string;
}

export interface Message {
  id: string;
  booking_id: string;
  sender_id: string;
  receiver_id: string;
  content: string;
  is_read: boolean;
  created_at: string;
  sender_name?: string;
}
