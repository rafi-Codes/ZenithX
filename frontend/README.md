# ZenithX Frontend

Next.js 14+ frontend for the ZenithX peer tutoring marketplace.

## Technology Stack

- **Framework**: Next.js 14+ (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Components**: shadcn/ui (Radix UI primitives)
- **State Management**: 
  - React Query (TanStack Query) for server state
  - Zustand for client state
- **HTTP Client**: Axios
- **Validation**: Zod

## Setup Instructions

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment variables:
```bash
cp .env.local.example .env.local
# Edit .env.local with your configuration
```

4. Run the development server:
```bash
npm run dev
```

The application will be available at http://localhost:3000

### Build for Production

```bash
npm run build
npm start
```

### Linting

```bash
npm run lint
```

## Project Structure

```
frontend/
├── src/
│   ├── app/               # Next.js App Router pages
│   │   ├── (auth)/        # Authentication pages
│   │   ├── (dashboard)/   # Dashboard pages (student/tutor)
│   │   ├── (public)/      # Public pages
│   │   ├── (admin)/       # Admin dashboard
│   │   ├── layout.tsx     # Root layout
│   │   └── globals.css    # Global styles
│   ├── components/        # React components
│   │   ├── ui/            # shadcn/ui components
│   │   ├── auth/          # Auth components
│   │   ├── tutor/         # Tutor components
│   │   ├── booking/       # Booking components
│   │   ├── review/        # Review components
│   │   ├── message/       # Messaging components
│   │   └── common/        # Shared components
│   ├── lib/               # Utility libraries
│   │   ├── api.ts         # API client
│   │   ├── auth.ts        # Auth utilities
│   │   ├── formatters.ts  # Date/currency formatters
│   │   └── constants.ts   # App constants
│   ├── hooks/             # Custom React hooks
│   │   ├── useAuth.ts
│   │   ├── useTutors.ts
│   │   └── useBookings.ts
│   ├── stores/            # Zustand stores
│   │   └── authStore.ts
│   └── types/             # TypeScript types
│       └── index.ts
├── public/                # Static assets
└── package.json
```

## Environment Variables

- `NEXT_PUBLIC_API_URL` - Backend API URL (default: http://localhost:8000/api/v1)

## Key Features

- **Authentication**: Login, register, password reset
- **Tutor Discovery**: Search, filter, and sort tutors
- **Booking Management**: Create, accept, decline, cancel bookings
- **Messaging**: In-app messaging between students and tutors
- **Reviews**: Rate and review tutors after sessions
- **Responsive Design**: Mobile-first, works on all devices

## Deployment

### Vercel (Recommended)

1. Connect GitHub repository
2. Add environment variables
3. Deploy

### Netlify

1. Connect GitHub repository
2. Configure build settings
3. Add environment variables
4. Deploy

## License

MIT
