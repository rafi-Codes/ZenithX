# ZenithX API Routes

## Base URL
- **Development**: `http://localhost:8000/api/v1`
- **Production**: `https://api.zenithx.com/api/v1`

## API Versioning
All endpoints are versioned under `/api/v1/`. Future breaking changes will be released under `/api/v2/`.

## Authentication
- **Method**: JWT Bearer Token
- **Header**: `Authorization: Bearer <access_token>`
- **Token Type**: Access tokens (15 min expiry) + Refresh tokens (7 days expiry)
- **Public Endpoints**: Marked with 🔓 (no auth required)
- **Protected Endpoints**: Marked with 🔒 (auth required)

## Response Format
All API responses follow this envelope:
```json
{
  "success": true,
  "data": { ... },
  "error": null,
  "meta": {
    "page": 1,
    "limit": 20,
    "total": 100
  }
}
```

Error response:
```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": { ... }
  },
  "meta": null
}
```

---

## Authentication Endpoints

### POST /auth/register
🔓 Register a new user account

**Request Body:**
```json
{
  "email": "student@example.com",
  "password": "SecurePass123!",
  "first_name": "John",
  "last_name": "Doe",
  "role": "student"
}
```

**Response:** 201 Created
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid",
      "email": "student@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "student",
      "is_email_verified": false
    },
    "access_token": "jwt_token",
    "refresh_token": "refresh_token"
  }
}
```

### POST /auth/login
🔓 Login with email/password

**Request Body:**
```json
{
  "email": "student@example.com",
  "password": "SecurePass123!"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "user": { ... },
    "access_token": "jwt_token",
    "refresh_token": "refresh_token"
  }
}
```

### POST /auth/google
🔓 Login/register with Google OAuth

**Request Body:**
```json
{
  "id_token": "google_id_token"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "user": { ... },
    "access_token": "jwt_token",
    "refresh_token": "refresh_token"
  }
}
```

### POST /auth/refresh
🔓 Refresh access token

**Request Body:**
```json
{
  "refresh_token": "refresh_token"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "access_token": "new_jwt_token",
    "refresh_token": "new_refresh_token"
  }
}
```

### POST /auth/logout
🔒 Logout current session

**Request Headers:** `Authorization: Bearer <token>`

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Logged out successfully" }
}
```

### POST /auth/forgot-password
🔓 Request password reset email

**Request Body:**
```json
{
  "email": "student@example.com"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Password reset email sent" }
}
```

### POST /auth/reset-password
🔓 Reset password with token

**Request Body:**
```json
{
  "token": "reset_token",
  "new_password": "NewSecurePass123!"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Password reset successfully" }
}
```

### POST /auth/verify-email
🔓 Verify email address

**Request Body:**
```json
{
  "token": "verification_token"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Email verified successfully" }
}
```

---

## User Endpoints

### GET /users/me
🔒 Get current user profile

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "email": "student@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "display_name": "John D.",
    "profile_photo_url": "https://s3...",
    "role": "student",
    "is_email_verified": true,
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

### PATCH /users/me
🔒 Update current user profile

**Request Body:**
```json
{
  "first_name": "John",
  "last_name": "Smith",
  "display_name": "Johnny",
  "phone": "+1234567890"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "user": { ... } }
}
```

### POST /users/me/avatar
🔒 Upload profile photo

**Request:** `multipart/form-data`
- `file`: Image file (max 5MB, jpg/png/webp)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "profile_photo_url": "https://s3..."
  }
}
```

### POST /users/me/fcm-token
🔒 Register FCM device token for push notifications

**Request Body:**
```json
{
  "fcm_device_token": "device_token_string"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "FCM token registered" }
}
```

---

## Tutor Profile Endpoints

### POST /tutors/profile
🔒 Create tutor profile (students can become tutors)

**Request Body:**
```json
{
  "bio": "Experienced math tutor with 5 years of teaching",
  "university": "MIT",
  "degree": "BS Mathematics",
  "graduation_year": 2020,
  "hourly_rate_cents": 5000,
  "session_format": "online",
  "languages": ["English", "Spanish"],
  "video_intro_url": "https://youtube.com/..."
}
```

**Response:** 201 Created
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "uuid",
    "bio": "...",
    "university": "MIT",
    "degree": "BS Mathematics",
    "hourly_rate_cents": 5000,
    "session_format": "online",
    "languages": ["English", "Spanish"],
    "is_approved": false,
    "average_rating": null,
    "total_sessions": 0
  }
}
```

### GET /tutors/profile
🔒 Get current user's tutor profile

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "tutor_profile": { ... } }
}
```

### PATCH /tutors/profile
🔒 Update tutor profile

**Request Body:** (partial update allowed)
```json
{
  "bio": "Updated bio",
  "hourly_rate_cents": 6000
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "tutor_profile": { ... } }
}
```

### POST /tutors/profile/subjects
🔒 Add subject to tutor profile

**Request Body:**
```json
{
  "subject_id": "uuid",
  "proficiency_level": "advanced"
}
```

**Response:** 201 Created
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "subject_id": "uuid",
    "subject_name": "MATH 201",
    "proficiency_level": "advanced"
  }
}
```

### DELETE /tutors/profile/subjects/{subject_id}
🔒 Remove subject from tutor profile

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Subject removed" }
}
```

### POST /tutors/profile/time-slots
🔒 Add availability time slot

**Request Body:**
```json
{
  "day_of_week": 1,
  "start_time": "09:00:00",
  "end_time": "17:00:00",
  "timezone": "America/New_York"
}
```

**Response:** 201 Created
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "day_of_week": 1,
    "start_time": "09:00:00",
    "end_time": "17:00:00",
    "is_available": true
  }
}
```

### PATCH /tutors/profile/time-slots/{slot_id}
🔒 Update time slot availability

**Request Body:**
```json
{
  "is_available": false
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "time_slot": { ... } }
}
```

### DELETE /tutors/profile/time-slots/{slot_id}
🔒 Remove time slot

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Time slot removed" }
}
```

---

## Tutor Discovery Endpoints

### GET /tutors
🔓 Search and discover tutors

**Query Parameters:**
- `search` (string): Search by name, subject, or keyword
- `subject_id` (uuid): Filter by subject
- `min_price` (integer): Minimum hourly rate (cents)
- `max_price` (integer): Maximum hourly rate (cents)
- `min_rating` (float): Minimum average rating
- `session_format` (enum): online, in_person, both
- `language` (string): Filter by language
- `sort_by` (enum): relevance, price_low, price_high, rating, sessions
- `page` (integer): Page number (default: 1)
- `limit` (integer): Items per page (default: 20, max: 50)

**Example:** `GET /tutors?search=math&min_rating=4.0&session_format=online&page=1&limit=20`

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "tutors": [
      {
        "id": "uuid",
        "user": {
          "first_name": "Jane",
          "last_name": "Smith",
          "display_name": "Jane S.",
          "profile_photo_url": "https://s3..."
        },
        "bio": "...",
        "university": "Stanford",
        "hourly_rate_cents": 7500,
        "session_format": "online",
        "languages": ["English"],
        "average_rating": 4.8,
        "total_sessions": 45,
        "subjects": ["MATH 201", "MATH 301"]
      }
    ],
    "meta": {
      "page": 1,
      "limit": 20,
      "total": 150
    }
  }
}
```

### GET /tutors/{tutor_id}
🔓 Get tutor profile details

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user": { ... },
    "bio": "...",
    "university": "Stanford",
    "degree": "MS Mathematics",
    "graduation_year": 2021,
    "hourly_rate_cents": 7500,
    "session_format": "both",
    "languages": ["English", "French"],
    "video_intro_url": "https://youtube.com/...",
    "average_rating": 4.8,
    "total_sessions": 45,
    "is_approved": true,
    "subjects": [
      {
        "id": "uuid",
        "name": "MATH 201",
        "category": "Mathematics",
        "proficiency_level": "expert"
      }
    ],
    "time_slots": [
      {
        "id": "uuid",
        "day_of_week": 1,
        "start_time": "09:00:00",
        "end_time": "17:00:00",
        "timezone": "America/New_York"
      }
    ],
    "reviews": [
      {
        "id": "uuid",
        "rating": 5,
        "comment": "Excellent tutor!",
        "student_name": "John D.",
        "created_at": "2024-01-15T00:00:00Z"
      }
    ]
  }
}
```

---

## Subject Endpoints

### GET /subjects
🔓 List all available subjects

**Query Parameters:**
- `category` (string): Filter by category
- `search` (string): Search by name

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "subjects": [
      {
        "id": "uuid",
        "name": "MATH 201",
        "category": "Mathematics",
        "description": "Calculus I"
      }
    ]
  }
}
```

---

## Booking Endpoints

### POST /bookings
🔒 Create a booking request

**Request Body:**
```json
{
  "tutor_profile_id": "uuid",
  "time_slot_id": "uuid",
  "scheduled_date": "2024-02-01",
  "scheduled_time": "10:00:00",
  "duration_minutes": 60,
  "session_format": "online",
  "notes": "Need help with derivatives"
}
```

**Response:** 201 Created
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "student_id": "uuid",
    "tutor_profile_id": "uuid",
    "status": "pending",
    "scheduled_date": "2024-02-01",
    "scheduled_time": "10:00:00",
    "duration_minutes": 60,
    "session_format": "online",
    "notes": "Need help with derivatives",
    "created_at": "2024-01-20T00:00:00Z"
  }
}
```

### GET /bookings
🔒 Get current user's bookings

**Query Parameters:**
- `status` (enum): Filter by status
- `role` (enum): student or tutor (default: based on user role)
- `page` (integer)
- `limit` (integer)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "bookings": [
      {
        "id": "uuid",
        "status": "confirmed",
        "scheduled_date": "2024-02-01",
        "scheduled_time": "10:00:00",
        "duration_minutes": 60,
        "tutor": {
          "first_name": "Jane",
          "last_name": "Smith",
          "profile_photo_url": "https://s3..."
        },
        "student": {
          "first_name": "John",
          "last_name": "Doe"
        }
      }
    ],
    "meta": { "page": 1, "limit": 20, "total": 5 }
  }
}
```

### GET /bookings/{booking_id}
🔒 Get booking details

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "booking": { ... } }
}
```

### PATCH /bookings/{booking_id}/accept
🔒 Tutor accepts booking (tutor only)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "booking": { ... },
    "message": "Booking accepted"
  }
}
```

### PATCH /bookings/{booking_id}/decline
🔒 Tutor declines booking (tutor only)

**Request Body:**
```json
{
  "reason": "Not available at that time"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Booking declined" }
}
```

### PATCH /bookings/{booking_id}/cancel
🔒 Cancel booking (student or tutor)

**Request Body:**
```json
{
  "reason": "Schedule conflict"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Booking cancelled" }
}
```

### PATCH /bookings/{booking_id}/complete
🔒 Mark booking as completed (tutor only)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "booking": { ... },
    "message": "Booking marked as complete"
  }
}
```

---

## Review Endpoints

### POST /reviews
🔒 Create a review (student only, after booking completion)

**Request Body:**
```json
{
  "booking_id": "uuid",
  "tutor_profile_id": "uuid",
  "rating": 5,
  "comment": "Amazing tutor, very patient!"
}
```

**Response:** 201 Created
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "booking_id": "uuid",
    "tutor_profile_id": "uuid",
    "rating": 5,
    "comment": "Amazing tutor, very patient!",
    "created_at": "2024-02-02T00:00:00Z"
  }
}
```

### GET /tutors/{tutor_id}/reviews
🔓 Get tutor's reviews

**Query Parameters:**
- `page` (integer)
- `limit` (integer)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "reviews": [
      {
        "id": "uuid",
        "rating": 5,
        "comment": "Amazing tutor!",
        "student_name": "John D.",
        "created_at": "2024-01-15T00:00:00Z"
      }
    ],
    "meta": { "page": 1, "limit": 20, "total": 45 }
  }
}
```

---

## Messaging Endpoints

### GET /bookings/{booking_id}/messages
🔒 Get messages for a booking

**Query Parameters:**
- `page` (integer)
- `limit` (integer)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "messages": [
      {
        "id": "uuid",
        "sender_id": "uuid",
        "sender_name": "John Doe",
        "content": "Hi, looking forward to our session!",
        "is_read": true,
        "created_at": "2024-01-20T10:00:00Z"
      }
    ],
    "meta": { "page": 1, "limit": 50, "total": 10 }
  }
}
```

### POST /bookings/{booking_id}/messages
🔒 Send a message

**Request Body:**
```json
{
  "receiver_id": "uuid",
  "content": "Thanks for the session!"
}
```

**Response:** 201 Created
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "sender_id": "uuid",
    "receiver_id": "uuid",
    "content": "Thanks for the session!",
    "is_read": false,
    "created_at": "2024-01-20T10:30:00Z"
  }
}
```

### PATCH /messages/{message_id}/read
🔒 Mark message as read

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Message marked as read" }
}
```

---

## Payment Endpoints (Phase 1.5)

### POST /payments/create-intent
🔒 Create Stripe payment intent for booking

**Request Body:**
```json
{
  "booking_id": "uuid"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "client_secret": "pi_123_secret",
    "amount_cents": 5000,
    "currency": "USD"
  }
}
```

### POST /payments/confirm
🔒 Confirm payment after Stripe success

**Request Body:**
```json
{
  "payment_intent_id": "pi_123"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "payment": { ... },
    "message": "Payment confirmed"
  }
}
```

---

## Admin Endpoints

### GET /admin/users
🔒 List all users (admin only)

**Query Parameters:**
- `role` (enum): Filter by role
- `search` (string): Search by email or name
- `page` (integer)
- `limit` (integer)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "users": [ ... ],
    "meta": { "page": 1, "limit": 50, "total": 1000 }
  }
}
```

### PATCH /admin/tutors/{tutor_id}/approve
🔒 Approve tutor profile (admin only)

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Tutor approved" }
}
```

### PATCH /admin/tutors/{tutor_id}/reject
🔒 Reject tutor profile (admin only)

**Request Body:**
```json
{
  "reason": "Incomplete profile"
}
```

**Response:** 200 OK
```json
{
  "success": true,
  "data": { "message": "Tutor rejected" }
}
```

### GET /admin/analytics
🔒 Get platform analytics (admin only)

**Response:** 200 OK
```json
{
  "success": true,
  "data": {
    "total_users": 1500,
    "total_tutors": 200,
    "total_sessions": 5000,
    "total_revenue_cents": 25000000,
    "active_tutors": 150,
    "active_students": 800
  }
}
```

---

## Health Check

### GET /health
🔓 API health check

**Response:** 200 OK
```json
{
  "status": "healthy",
  "timestamp": "2024-01-20T00:00:00Z",
  "version": "1.0.0"
}
```

---

## Rate Limiting
- **Authenticated users**: 100 requests per minute
- **Anonymous users**: 20 requests per minute
- **Headers included**: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`

## Error Codes
| Code | Description |
|------|-------------|
| VALIDATION_ERROR | Invalid input data |
| UNAUTHORIZED | Missing or invalid authentication |
| FORBIDDEN | Insufficient permissions |
| NOT_FOUND | Resource not found |
| CONFLICT | Resource conflict (e.g., duplicate email) |
| RATE_LIMIT_EXCEEDED | Too many requests |
| INTERNAL_ERROR | Server error |
