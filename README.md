# ZenithX - Peer Tutoring Marketplace

A two-sided marketplace where students can discover, compare, and book peer tutors, and where tutors can create accounts, set up profiles, list the courses they teach, define their hourly/session rates, and manage their availability.

## Architecture

ZenithX is built with an **API-first architecture** to support both web and native Android clients consuming the same backend.

### Technology Stack

**Backend:**
- Python FastAPI (RESTful API with auto-generated OpenAPI docs)
- PostgreSQL with SQLAlchemy ORM
- Redis for caching and rate limiting
- Celery for background tasks
- JWT-based authentication with refresh tokens
- AWS S3 / Cloudflare R2 for file storage
- Stripe for payments

**Frontend:**
- Next.js 14+ (App Router) with TypeScript
- Tailwind CSS for styling
- shadcn/ui for component primitives
- React Query (TanStack Query) for server state
- Zustand for client state

## Project Structure

```
ZenithX/
├── backend/          # FastAPI backend
├── frontend/         # Next.js frontend
├── docs/             # Documentation
└── docker-compose.yml
```

## Features

### Phase 1 (Current)
- ✅ User authentication (email/password + Google OAuth)
- ✅ JWT-based auth with refresh tokens
- ✅ Tutor profiles with subjects, availability, pricing
- ✅ Student discovery and search with filters
- ✅ Booking and session management
- ✅ Reviews and ratings system
- ✅ In-app messaging
- ⏳ Payments (Stripe Connect)
- ⏳ Admin dashboard

### Future Phases
- Phase 2: Native Android app (Kotlin + Jetpack Compose)
- Phase 3: Group sessions / cohort-based tutoring
- Phase 4: AI-powered tutor matching
- Phase 5: Subscription plans for students

## Quick Start

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration
createdb zenithx
alembic upgrade head
uvicorn app.main:app --reload
```

Backend will be available at http://localhost:8000
API docs at http://localhost:8000/docs

### Frontend Setup

```bash
cd frontend
npm install
cp .env.local.example .env.local
# Edit .env.local with your configuration
npm run dev
```

Frontend will be available at http://localhost:3000

### Using Docker Compose

```bash
docker-compose up -d
```

This will start:
- PostgreSQL database
- Redis cache
- FastAPI backend
- Next.js frontend

## API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **API Routes**: See [docs/api-routes.md](docs/api-routes.md)
- **Database Schema**: See [docs/database-schema.md](docs/database-schema.md)

## Environment Variables

### Backend (.env)
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `JWT_SECRET_KEY` - JWT signing secret
- `STRIPE_SECRET_KEY` - Stripe API key
- `AWS_ACCESS_KEY_ID` - AWS access key
- And more... see `backend/.env.example`

### Frontend (.env.local)
- `NEXT_PUBLIC_API_URL` - Backend API URL
- And more... see `frontend/.env.local.example`

## Database Schema

The database includes the following main tables:
- `users` - User accounts (students, tutors, admins)
- `tutor_profiles` - Extended tutor information
- `subjects` - Available subjects/courses
- `tutor_subjects` - Many-to-many relationship
- `time_slots` - Tutor availability
- `bookings` - Session bookings
- `reviews` - Tutor reviews
- `messages` - In-app messaging
- `payments` - Payment records

See [docs/database-schema.md](docs/database-schema.md) for complete schema documentation.

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Deployment

### Backend Deployment Options
- **Railway**: Easy deployment with managed PostgreSQL and Redis
- **Render**: Similar to Railway with good free tier
- **AWS**: Full control with EC2, RDS, ElastiCache

### Frontend Deployment Options
- **Vercel**: Recommended for Next.js
- **Netlify**: Alternative with good performance
- **Railway**: Can deploy both frontend and backend together

See [docs/deployment.md](docs/deployment.md) for detailed deployment guides.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.
