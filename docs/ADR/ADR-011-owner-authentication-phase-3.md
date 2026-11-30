# ADR-011: Owner authentication direction for Phase 3

- **Status:** Accepted for Phase 3; not implemented in Phase 2
- **Date:** 2026-11-30

## Context

The Owner approved the authentication direction for the next phase. Epic 01 is
limited to project foundation and must not implement authentication.

## Decision

For Phase 3, implement first-party authentication with FastAPI, secure
HttpOnly sessions, and TOTP multi-factor authentication. Bootstrap the Owner
through a secure CLI script; do not provide public registration.

## Consequences

- This record does not authorize or include authentication code in Phase 2.
- Session lifecycle, recovery, rate limiting, secret handling, and CLI bootstrap
  behavior must be designed and tested as part of Phase 3 before use.
