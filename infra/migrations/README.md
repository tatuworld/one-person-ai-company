# Database migrations

Alembic reads its configuration from `apps/api/alembic.ini` and migration
scripts from `infra/migrations/versions`. Create and review versioned,
non-destructive migrations as the schema is introduced in later phases. This
foundation includes an empty metadata base; no business schema is applied.
