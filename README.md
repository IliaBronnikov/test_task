# Interview assignment - User service

This repository contains a small FastAPI service that implements CRUD operations for a GitHub-like `User` model, backed by PostgreSQL. The project includes: a clear DDD-like structure (repository, service, router), async SQLAlchemy ORM models, OpenAPI docs, logging, Dockerfile, docker-compose for local development with Postgres, and pytest-based tests that use a separate test database.

Features
- Create, read, update and delete users via REST endpoints under `/users`.
- Pydantic schemas (v2) for input/output validation and serialization.
- Async SQLAlchemy models and repository/service layers.
- Lifespan startup creates DB tables automatically when the app starts.
- Docker Compose with a PostgreSQL service for local development.
- Tests use an isolated temporary Postgres database when available, otherwise an in-memory SQLite fallback.

Environment
1. Create a `.env` file in the repository root with the following variables (example values):

POSTGRES_USER=user
POSTGRES_PASSWORD=pass
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_NAME=db
DEBUG=false

Adjust values to your environment. The `POSTGRES_HOST` is set to `postgres` to work with the docker-compose setup.

Run in Docker (recommended)
1. Build and start services:

docker compose up --build -d

2. The API will be available at http://localhost:8000. Open the interactive docs at http://localhost:8000/docs.

Running tests
1. Locally (requires Python 3.11+ and dev deps installed):

python3 -m pip install -r requirements.txt  # or install dev extras in pyproject
python3 -m pytest -q

Tests will try to connect to the Postgres configured in `.env`. If Postgres is reachable, the test harness will create a temporary database for isolation and drop it on teardown. If Postgres is not reachable the tests fall back to an in-memory SQLite database.

Notes and troubleshooting
- If you use Docker Compose, ensure `docker compose up -d` is running before running tests that expect Postgres.
- If tests fail with DB connection issues, check your `.env` and docker compose status.
- The app exposes OpenAPI at `/docs` and ReDoc at `/redoc`.

## Prerequisites

- Install [Docker](https://docs.docker.com/engine/install/)
- Install [fastapi](https://fastapi.tiangolo.com/)