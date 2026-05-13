# ZenithX Backend API

FastAPI-based backend for the ZenithX peer tutoring marketplace.

## Technology Stack

- **Framework**: FastAPI 0.109+
- **Database**: PostgreSQL 15+
- **ORM**: SQLAlchemy 2.0
- **Migrations**: Alembic
- **Authentication**: JWT (python-jose)
- **Cache**: Redis
- **Background Tasks**: Celery
- **File Storage**: AWS S3 / Cloudflare R2
- **Payments**: Stripe

## Setup Instructions

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis 7+

### Installation

1. Clone the repository:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Set up PostgreSQL database:
```bash
# Create database
createdb zenithx

# Run migrations
alembic upgrade head
```

6. Start Redis:
```bash
redis-server
```

### Running the Server

Development:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Production:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Database Migrations

Create new migration:
```bash
alembic revision --autogenerate -m "description"
```

Apply migrations:
```bash
alembic upgrade head
```

Rollback migration:
```bash
alembic downgrade -1
```

### Running Tests

```bash
pytest
```

With coverage:
```bash
pytest --cov=app --cov-report=html
```

## Environment Variables

See `.env.example` for all required environment variables.

## Project Structure

```
backend/
├── app/
│   ├── api/           # API routes
│   ├── core/          # Core functionality (config, security, deps)
│   ├── db/            # Database configuration
│   ├── models/        # SQLAlchemy models
│   ├── schemas/       # Pydantic schemas
│   ├── services/      # Business logic
│   ├── tasks/         # Celery background tasks
│   ├── utils/         # Utility functions
│   └── middleware/    # Custom middleware
├── alembic/           # Database migrations
├── tests/             # Test suite
└── scripts/           # Utility scripts
```

## API Endpoints

See `/docs/api-routes.md` for complete API documentation.

## Deployment

### Railway

1. Connect GitHub repository
2. Add environment variables
3. Deploy

### Render

1. Connect GitHub repository
2. Configure PostgreSQL and Redis add-ons
3. Add environment variables
4. Deploy

## License

MIT
