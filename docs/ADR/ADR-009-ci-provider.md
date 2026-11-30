# ADR-009: CI provider

- **Status:** Accepted
- **Date:** 2026-11-29

## Context

The project requires CI for lint, typechecking, tests, and the web build. No CI
provider or remote repository had been configured.

## Decision

Use GitHub Actions for the Sprint 1 CI workflow, as selected by the Owner.
Pin third-party actions to verified commit SHAs and grant only read access to
repository contents. The workflow performs checks only; it does not deploy or
access external integrations.

## Consequences

- The workflow is stored at `.github/workflows/ci.yml`.
- A GitHub remote and a push or pull request are required to execute it remotely.
- No remote was provided for this phase, so the repository remains local-only.
- No credentials or repository secrets are required by the current checks.
