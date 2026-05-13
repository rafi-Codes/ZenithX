# ZenithX Database Schema

## Technology Stack
- **Database**: PostgreSQL 15+
- **ORM**: SQLAlchemy 2.0 with Alembic for migrations
- **Cache**: Redis for session cache and rate limiting

## ERD Overview

```
┌─────────────┐       ┌─────────────────┐       ┌──────────────────┐
│   users     │───────│  tutor_profiles │───────│ tutor_subjects  │
└─────────────┘       └─────────────────┘       └──────────────────┘
       │                       │                       │
       │                       │                       │
       ▼                       ▼                       ▼
┌─────────────┐       ┌─────────────────┐       ┌──────────────────┐
│  bookings   │───────│   time_slots    │───────│    subjects      │
└─────────────┘       └─────────────────┘       └──────────────────┘
       │                       │
       │                       │
       ▼                       ▼
┌─────────────┐       ┌─────────────────┐
│  reviews    │       │    messages     │
└─────────────┘       └─────────────────┘
       │
       ▼
┌─────────────┐
│  payments   │
└─────────────┘
```

## Table Definitions

### 1. users
Core user table supporting both students and tutors.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User email |
| password_hash | VARCHAR(255) | NOT NULL | Bcrypt hashed password |
| role | ENUM('student', 'tutor', 'admin') | NOT NULL, DEFAULT 'student' | User role |
| first_name | VARCHAR(100) | NOT NULL | First name |
| last_name | VARCHAR(100) | NOT NULL | Last name |
| display_name | VARCHAR(100) | | Display name (optional) |
| profile_photo_url | VARCHAR(500) | | S3 URL for profile photo |
| phone | VARCHAR(20) | | Phone number |
| date_of_birth | DATE | | Date of birth |
| is_email_verified | BOOLEAN | DEFAULT FALSE | Email verification status |
| is_active | BOOLEAN | DEFAULT TRUE | Account active status |
| google_id | VARCHAR(255) | UNIQUE | Google OAuth ID |
| fcm_device_token | VARCHAR(500) | | Firebase Cloud Messaging token |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | DEFAULT NOW() | Last update timestamp |

**Indexes:**
- idx_users_email (email)
- idx_users_role (role)
- idx_users_google_id (google_id)

### 2. tutor_profiles
Extended profile information for tutors.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| user_id | UUID | FK → users.id, UNIQUE, NOT NULL | Reference to user |
| bio | TEXT | | Tutor biography |
| university | VARCHAR(255) | | University/institution |
| degree | VARCHAR(255) | | Degree/qualification |
| graduation_year | INTEGER | | Graduation year |
| hourly_rate_cents | INTEGER | NOT NULL | Hourly rate in cents |
| session_format | ENUM('online', 'in_person', 'both') | NOT NULL, DEFAULT 'online' | Session format |
| video_intro_url | VARCHAR(500) | | YouTube/S3 video URL |
| languages | TEXT[] | DEFAULT ARRAY[]::TEXT[] | Languages spoken (array) |
| is_approved | BOOLEAN | DEFAULT FALSE | Admin approval status |
| total_sessions | INTEGER | DEFAULT 0 | Total completed sessions |
| average_rating | DECIMAL(3,2) | | Average rating (0.00-5.00) |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | DEFAULT NOW() | Last update timestamp |

**Indexes:**
- idx_tutor_profiles_user_id (user_id)
- idx_tutor_profiles_is_approved (is_approved)
- idx_tutor_profiles_average_rating (average_rating)

### 3. subjects
Available subjects/courses that tutors can teach.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| name | VARCHAR(255) | UNIQUE, NOT NULL | Subject name (e.g., "MATH 201") |
| category | VARCHAR(100) | NOT NULL | Category (e.g., "Mathematics") |
| description | TEXT | | Subject description |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |

**Indexes:**
- idx_subjects_name (name)
- idx_subjects_category (category)

### 4. tutor_subjects
Many-to-many relationship between tutors and subjects.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| tutor_profile_id | UUID | FK → tutor_profiles.id, NOT NULL | Reference to tutor profile |
| subject_id | UUID | FK → subjects.id, NOT NULL | Reference to subject |
| proficiency_level | ENUM('beginner', 'intermediate', 'advanced', 'expert') | DEFAULT 'intermediate' | Proficiency level |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |

**Indexes:**
- idx_tutor_subjects_tutor_profile_id (tutor_profile_id)
- idx_tutor_subjects_subject_id (subject_id)
- idx_tutor_subjects_unique (tutor_profile_id, subject_id) UNIQUE

### 5. time_slots
Tutor availability time slots.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| tutor_profile_id | UUID | FK → tutor_profiles.id, NOT NULL | Reference to tutor profile |
| day_of_week | INTEGER | NOT NULL, CHECK (0-6) | Day of week (0=Sunday, 6=Saturday) |
| start_time | TIME | NOT NULL | Start time (HH:MM:SS) |
| end_time | TIME | NOT NULL | End time (HH:MM:SS) |
| is_available | BOOLEAN | DEFAULT TRUE | Availability status |
| timezone | VARCHAR(50) | DEFAULT 'UTC' | Timezone (IANA format) |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | DEFAULT NOW() | Last update timestamp |

**Indexes:**
- idx_time_slots_tutor_profile_id (tutor_profile_id)
- idx_time_slots_day_of_week (day_of_week)

### 6. bookings
Session bookings between students and tutors.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| student_id | UUID | FK → users.id, NOT NULL | Reference to student |
| tutor_profile_id | UUID | FK → tutor_profiles.id, NOT NULL | Reference to tutor profile |
| time_slot_id | UUID | FK → time_slots.id, NOT NULL | Reference to time slot |
| scheduled_date | DATE | NOT NULL | Scheduled date |
| scheduled_time | TIME | NOT NULL | Scheduled time |
| duration_minutes | INTEGER | NOT NULL, DEFAULT 60 | Session duration in minutes |
| status | ENUM('pending', 'confirmed', 'completed', 'cancelled', 'no_show') | NOT NULL, DEFAULT 'pending' | Booking status |
| session_format | ENUM('online', 'in_person') | NOT NULL | Session format |
| meeting_link | VARCHAR(500) | | Video meeting link (for online) |
| location | VARCHAR(255) | | Physical location (for in-person) |
| notes | TEXT | | Student notes for the session |
| cancellation_reason | TEXT | | Reason for cancellation |
| cancelled_at | TIMESTAMP | | Cancellation timestamp |
| cancelled_by | UUID | FK → users.id | Who cancelled (student/tutor) |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | DEFAULT NOW() | Last update timestamp |

**Indexes:**
- idx_bookings_student_id (student_id)
- idx_bookings_tutor_profile_id (tutor_profile_id)
- idx_bookings_time_slot_id (time_slot_id)
- idx_bookings_status (status)
- idx_bookings_scheduled_date (scheduled_date)

### 7. reviews
Student reviews for tutors after completed sessions.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| booking_id | UUID | FK → bookings.id, UNIQUE, NOT NULL | Reference to booking |
| tutor_profile_id | UUID | FK → tutor_profiles.id, NOT NULL | Reference to tutor profile |
| student_id | UUID | FK → users.id, NOT NULL | Reference to student |
| rating | INTEGER | NOT NULL, CHECK (1-5) | Rating (1-5 stars) |
| comment | TEXT | | Review comment |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | DEFAULT NOW() | Last update timestamp |

**Indexes:**
- idx_reviews_booking_id (booking_id)
- idx_reviews_tutor_profile_id (tutor_profile_id)
- idx_reviews_student_id (student_id)
- idx_reviews_rating (rating)

### 8. messages
Direct messages between students and tutors.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| booking_id | UUID | FK → bookings.id, NOT NULL | Reference to booking |
| sender_id | UUID | FK → users.id, NOT NULL | Reference to sender |
| receiver_id | UUID | FK → users.id, NOT NULL | Reference to receiver |
| content | TEXT | NOT NULL | Message content |
| is_read | BOOLEAN | DEFAULT FALSE | Read status |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |

**Indexes:**
- idx_messages_booking_id (booking_id)
- idx_messages_sender_id (sender_id)
- idx_messages_receiver_id (receiver_id)
- idx_messages_created_at (created_at)

### 9. payments
Payment records for completed sessions.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PK, DEFAULT gen_random_uuid() | Unique identifier |
| booking_id | UUID | FK → bookings.id, UNIQUE, NOT NULL | Reference to booking |
| student_id | UUID | FK → users.id, NOT NULL | Reference to student |
| tutor_profile_id | UUID | FK → tutor_profiles.id, NOT NULL | Reference to tutor profile |
| amount_cents | INTEGER | NOT NULL | Payment amount in cents |
| currency | VARCHAR(3) | NOT NULL, DEFAULT 'USD' | Currency code (ISO 4217) |
| platform_fee_cents | INTEGER | NOT NULL | Platform commission in cents |
| tutor_payout_cents | INTEGER | NOT NULL | Amount paid to tutor in cents |
| stripe_payment_intent_id | VARCHAR(255) | UNIQUE | Stripe Payment Intent ID |
| stripe_transfer_id | VARCHAR(255) | UNIQUE | Stripe Transfer ID |
| status | ENUM('pending', 'processing', 'completed', 'failed', 'refunded') | NOT NULL, DEFAULT 'pending' | Payment status |
| paid_at | TIMESTAMP | | Payment completion timestamp |
| refunded_at | TIMESTAMP | | Refund timestamp |
| created_at | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | DEFAULT NOW() | Last update timestamp |

**Indexes:**
- idx_payments_booking_id (booking_id)
- idx_payments_student_id (student_id)
- idx_payments_tutor_profile_id (tutor_profile_id)
- idx_payments_status (status)
- idx_payments_stripe_payment_intent_id (stripe_payment_intent_id)

## Relationships Summary

- **users** 1:1 **tutor_profiles** (optional, only for tutors)
- **tutor_profiles** N:M **subjects** via **tutor_subjects**
- **tutor_profiles** 1:N **time_slots**
- **users** (students) 1:N **bookings**
- **tutor_profiles** 1:N **bookings**
- **time_slots** 1:N **bookings**
- **bookings** 1:1 **reviews** (optional, after completion)
- **bookings** 1:N **messages**
- **bookings** 1:1 **payments** (after confirmation)

## Currency Handling

All monetary values are stored in the smallest unit (cents) to avoid floating-point precision issues. Display conversion happens at the application layer.

## Timezone Handling

- All timestamps in database are stored in UTC
- Time slots include timezone field for proper conversion
- Frontend handles timezone display based on user's local timezone
