# ADR-009: CI provider

- **Status:** Accepted
- **Date:** 2026-11-29

## Context

The project requires CI for lint, typechecking, tests, migration validation,
and the web build. The Owner selected GitHub Actions and provided the GitHub
repository remote.

## Decision

Use GitHub Actions for the Sprint 1 CI workflow, as selected by the Owner.
Pin third-party actions to verified commit SHAs and grant only read access to
repository contents. The workflow performs checks only; it does not deploy or
access external integrations.

## Consequences

- The workflow is stored at `.github/workflows/ci.yml`.
- The repository remote is `origin`; pushes and pull requests trigger CI.
- The initial CI run exposed a test coupled to runner environment variables; a
  follow-up commit isolated the test, after which CI passed.
- No credentials or repository secrets are required by the current checks.
