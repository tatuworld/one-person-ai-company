# ADR-010: Local PostgreSQL and service readiness

- **Status:** Accepted
- **Date:** 2026-11-30

## Context

The approved development database is PostgreSQL on Windows. The foundation
needs a reproducible local setup, explicit configuration validation, and health
checks that distinguish an available API process from an available database.

## Decision

- Use the native PostgreSQL service on Windows for local development. Do not
  run Docker Compose locally on Windows, to preserve available RAM; retain
  `docker-compose.yml` as an architecture and CI artifact.
- Read database credentials from `DATABASE_URL` or the `POSTGRES_*` variables
  in the repository-root `.env` file. Treat passwords as secret values.
- Use SQLAlchemy with the psycopg driver and prepare Alembic migrations under
  `infra/migrations`; do not create business tables in the foundation phase.
- Make `/health` verify a database query and return HTTP 503 when the database
  is unavailable.

## Consequences

- PostgreSQL must be installed and running on the Windows host, with a
  provisioned database and credentials.
- The API cannot start without valid database configuration; `/health` performs
  a database query and returns HTTP 503 when the database is unavailable.
- Compose configuration is not part of local Windows startup validation.
