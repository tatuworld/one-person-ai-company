# ADR-008: Local runtime image versions

- **Status:** Accepted
- **Date:** 2026-11-29

## Context

The local Compose environment needs reproducible runtime images without
introducing a cloud or hosting-provider dependency.

## Decision

- Use the official PostgreSQL `18.7-bookworm` image.
- Use the official Node.js `24.14.1-bookworm-slim` image.
- Use the official Python `3.15.2-slim-bookworm` image.
- Mount PostgreSQL 18 data at `/var/lib/postgresql`, its version-specific
  volume location.

## Consequences

- These exact tags are available from the official image repositories at the
  time of this decision.
- Image tags are version-pinned but not digest-pinned; digest pinning and
  provenance verification remain follow-up work.
- Docker is unavailable in the current environment, so image builds and
  Compose runtime behavior remain unverified.
