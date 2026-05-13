# ZenithX Folder Structure

## Root Directory

```
ZenithX/
├── backend/                    # FastAPI backend
│   ├── alembic/               # Database migrations
│   │   ├── versions/          # Migration files
│   │   └── env.py             # Alembic configuration
│   ├── app/
│   │   ├── api/               # API routes (v1)
│   │   │   ├── v1/
│   │   │   │   ├── auth/      # Authentication endpoints
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── users/     # User management
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── tutors/    # Tutor profile endpoints
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── subjects/  # Subject management
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── bookings/  # Booking management
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── reviews/   # Review endpoints
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── messages/  # Messaging endpoints
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── payments/  # Payment endpoints (Phase 1.5)
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   ├── admin/     # Admin dashboard endpoints
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── router.py
│   │   │   │   │   ├── schemas.py
│   │   │   │   │   └── dependencies.py
│   │   │   │   └── __init__.py
│   │   │   └── __init__.py
│   │   ├── core/              # Core functionality
│   │   │   ├── __init__.py
│   │   │   ├── config.py      # Configuration settings
│   │   │   ├── security.py    # JWT, password hashing
│   │   │   ├── deps.py        # Common dependencies
│   │   │   └── exceptions.py  # Custom exceptions
│   │   ├── db/                # Database
│   │   │   ├── __init__.py
│   │   │   ├── base.py        # Base model
│   │   │   ├── session.py     # Database session
│   │   │   └── init_db.py     # Database initialization
│   │   ├── models/            # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── tutor_profile.py
│   │   │   ├── subject.py
│   │   │   ├── tutor_subject.py
│   │   │   ├── time_slot.py
│   │   │   ├── booking.py
│   │   │   ├── review.py
│   │   │   ├── message.py
│   │   │   └── payment.py
│   │   ├── schemas/           # Pydantic schemas (shared)
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── tutor.py
│   │   │   ├── booking.py
│   │   │   └── common.py
│   │   ├── services/          # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py
│   │   │   ├── tutor_service.py
│   │   │   ├── booking_service.py
│   │   │   ├── notification_service.py
│   │   │   └── payment_service.py
│   │   ├── tasks/             # Background tasks (Celery)
│   │   │   ├── __init__.py
│   │   │   ├── celery_app.py
│   │   │   ├── email_tasks.py
│   │   │   └── payment_tasks.py
│   │   ├── utils/             # Utility functions
│   │   │   ├── __init__.py
│   │   │   ├── s3.py          # S3/R2 file upload
│   │   │   ├── email.py       # Email templates
│   │   │   ├── pagination.py  # Pagination helpers
│   │   │   └── validators.py  # Custom validators
│   │   ├── middleware/        # Custom middleware
│   │   │   ├── __init__.py
│   │   │   ├── auth.py        # JWT authentication
│   │   │   ├── rate_limit.py  # Rate limiting
│   │   │   └── cors.py        # CORS configuration
│   │   ├── main.py            # FastAPI application entry
│   │   └── __init__.py
│   ├── tests/                 # Test suite
│   │   ├── __init__.py
│   │   ├── conftest.py        # Pytest configuration
│   │   ├── test_auth.py
│   │   ├── test_users.py
│   │   ├── test_tutors.py
│   │   ├── test_bookings.py
│   │   └── test_reviews.py
│   ├── scripts/               # Utility scripts
│   │   ├── seed_db.py         # Database seeding
│   │   └── create_admin.py    # Create admin user
│   ├── .env.example           # Environment variables template
│   ├── .env                   # Environment variables (gitignored)
│   ├── alembic.ini            # Alembic configuration
│   ├── pyproject.toml         # Python dependencies
│   ├── requirements.txt       # Pinned dependencies
│   └── README.md              # Backend documentation
│
├── frontend/                   # Next.js frontend
│   ├── src/
│   │   ├── app/               # App Router pages
│   │   │   ├── (auth)/        # Auth group
│   │   │   │   ├── login/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── register/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── forgot-password/
│   │   │   │   │   └── page.tsx
│   │   │   │   └── layout.tsx
│   │   │   ├── (dashboard)/   # Dashboard group
│   │   │   │   ├── student/
│   │   │   │   │   ├── dashboard/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   ├── bookings/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   ├── messages/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   └── layout.tsx
│   │   │   │   ├── tutor/
│   │   │   │   │   ├── dashboard/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   ├── profile/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   ├── schedule/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   ├── bookings/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   ├── earnings/
│   │   │   │   │   │   └── page.tsx
│   │   │   │   │   └── layout.tsx
│   │   │   │   └── layout.tsx
│   │   │   ├── (public)/      # Public pages
│   │   │   │   ├── page.tsx   # Landing page
│   │   │   │   ├── tutors/
│   │   │   │   │   ├── page.tsx       # Tutor search/discovery
│   │   │   │   │   └── [id]/
│   │   │   │   │       └── page.tsx   # Tutor profile detail
│   │   │   │   └── layout.tsx
│   │   │   ├── (admin)/       # Admin dashboard
│   │   │   │   ├── dashboard/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── users/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── tutors/
│   │   │   │   │   └── page.tsx
│   │   │   │   ├── sessions/
│   │   │   │   │   └── page.tsx
│   │   │   │   └── layout.tsx
│   │   │   ├── api/           # API routes (if needed for Next.js features)
│   │   │   ├── layout.tsx     # Root layout
│   │   │   ├── globals.css    # Global styles
│   │   │   └── error.tsx      # Error boundary
│   │   ├── components/        # React components
│   │   │   ├── ui/            # shadcn/ui components
│   │   │   │   ├── button.tsx
│   │   │   │   ├── input.tsx
│   │   │   │   ├── card.tsx
│   │   │   │   ├── dialog.tsx
│   │   │   │   ├── dropdown-menu.tsx
│   │   │   │   ├── form.tsx
│   │   │   │   ├── select.tsx
│   │   │   │   ├── tabs.tsx
│   │   │   │   ├── badge.tsx
│   │   │   │   ├── avatar.tsx
│   │   │   │   ├── calendar.tsx
│   │   │   │   └── ...
│   │   │   ├── auth/          # Auth components
│   │   │   │   ├── LoginForm.tsx
│   │   │   │   ├── RegisterForm.tsx
│   │   │   │   ├── ProfileSetupWizard.tsx
│   │   │   │   └── ProtectedRoute.tsx
│   │   │   ├── tutor/         # Tutor components
│   │   │   │   ├── TutorCard.tsx
│   │   │   │   ├── TutorProfile.tsx
│   │   │   │   ├── TutorSearchFilters.tsx
│   │   │   │   ├── AvailabilityCalendar.tsx
│   │   │   │   └── SubjectSelector.tsx
│   │   │   ├── booking/       # Booking components
│   │   │   │   ├── BookingCard.tsx
│   │   │   │   ├── BookingModal.tsx
│   │   │   │   ├── TimeSlotPicker.tsx
│   │   │   │   └── SessionStatusBadge.tsx
│   │   │   ├── review/        # Review components
│   │   │   │   ├── ReviewCard.tsx
│   │   │   │   ├── ReviewForm.tsx
│   │   │   │   ├── RatingStars.tsx
│   │   │   │   └── ReviewList.tsx
│   │   │   ├── message/       # Messaging components
│   │   │   │   ├── MessageThread.tsx
│   │   │   │   ├── MessageInput.tsx
│   │   │   │   └── MessageList.tsx
│   │   │   └── common/        # Shared components
│   │   │       ├── Header.tsx
│   │   │       ├── Footer.tsx
│   │   │       ├── LoadingSpinner.tsx
│   │   │       ├── ErrorBoundary.tsx
│   │   │       ├── PageHeader.tsx
│   │   │       └── EmptyState.tsx
│   │   ├── lib/               # Utility libraries
│   │   │   ├── api.ts         # API client (fetch wrapper)
│   │   │   ├── auth.ts        # Auth utilities (JWT handling)
│   │   │   ├── validations.ts # Zod schemas
│   │   │   ├── formatters.ts  # Date/currency formatters
│   │   │   └── constants.ts   # App constants
│   │   ├── hooks/             # Custom React hooks
│   │   │   ├── useAuth.ts
│   │   │   ├── useTutors.ts
│   │   │   ├── useBookings.ts
│   │   │   ├── useMessages.ts
│   │   │   └── usePagination.ts
│   │   ├── stores/            # Zustand stores
│   │   │   ├── authStore.ts
│   │   │   ├── uiStore.ts
│   │   │   └── bookingStore.ts
│   │   └── types/             # TypeScript types
│   │       ├── index.ts
│   │       ├── user.ts
│   │       ├── tutor.ts
│   │       ├── booking.ts
│   │       └── api.ts
│   ├── public/                # Static assets
│   │   ├── images/
│   │   ├── icons/
│   │   └── favicon.ico
│   ├── .env.local.example     # Environment variables template
│   ├── .env.local             # Environment variables (gitignored)
│   ├── next.config.js         # Next.js configuration
│   ├── tailwind.config.ts     # Tailwind CSS configuration
│   ├── tsconfig.json          # TypeScript configuration
│   ├── components.json        # shadcn/ui configuration
│   ├── package.json           # Node dependencies
│   └── README.md              # Frontend documentation
│
├── docs/                      # Documentation
│   ├── database-schema.md     # Database schema documentation
│   ├── folder-structure.md    # This file
│   ├── api-routes.md          # API route documentation
│   ├── deployment.md          # Deployment guide
│   └── openapi-spec.json      # Auto-generated OpenAPI spec
│
├── docker-compose.yml         # Docker Compose for local development
├── .gitignore                 # Git ignore rules
├── README.md                  # Project README
└── LICENSE                    # License file
```

## Key Design Decisions

### Backend Structure
- **Feature-based routing**: Each API feature (auth, tutors, bookings) has its own module with router, schemas, and dependencies
- **Service layer**: Business logic separated into services for reusability and testing
- **Background tasks**: Celery for async operations (email, payouts)
- **Middleware**: Custom middleware for auth, rate limiting, and CORS

### Frontend Structure
- **App Router**: Next.js 14+ App Router with route groups for organization
- **Component organization**: Separated by feature (auth, tutor, booking) and shared UI components
- **State management**: React Query for server state, Zustand for client state
- **Type safety**: TypeScript types in dedicated folder

### Shared Patterns
- **Environment variables**: Separate .env files for backend and frontend
- **Git ignore**: Proper exclusions for secrets and build artifacts
- **Documentation**: Comprehensive docs folder with schema, routes, and deployment guides
