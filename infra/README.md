# Infrastructure

Local Dockerfiles are in `docker/`; Alembic migration configuration is in
`../apps/api/alembic.ini` and migration scripts are in `migrations/`. The
Compose PostgreSQL service binds to loopback for local Windows development.
No production deployment target has been selected.
