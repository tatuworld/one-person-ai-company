# ADR-010: Local PostgreSQL and service readiness

- **Status:** Accepted
- **Date:** 2026-11-30

## Context

The approved development database is PostgreSQL on Windows. The foundation
needs a reproducible local setup, explicit configuration validation, and health
checks that distinguish an available API process from an available database.

## Decision

- Use PostgreSQL 18 for local development. Docker Compose provides the default
  local instance, bound only to `127.0.0.1`; a native Windows PostgreSQL
  installation can also be used when running the applications directly.
- Read database credentials and connection settings from environment variables
  or the repository-root `.env` file. Treat passwords as secret values.
- Use SQLAlchemy with the psycopg driver and prepare Alembic migrations under
  `infra/migrations`; do not create business tables in the foundation phase.
- Make `/health` verify a database query and return HTTP 503 when the database
  is unavailable.

## Consequences

- Docker Compose is the documented one-command local stack; Docker Desktop is
  required to validate and run it.
- The API cannot start without required PostgreSQL settings.
- The Compose health dependency prevents the API container from starting before
  PostgreSQL is ready.
- No PostgreSQL server or Docker runtime is bundled with the repository.
