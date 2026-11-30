# ADR-007: JavaScript and Python package managers

- **Status:** Accepted
- **Date:** 2026-11-29

## Context

The monorepo contains a Next.js/TypeScript application and a FastAPI/Python
application. The workspace provides npm and Python; it does not provide pnpm,
yarn, or uv initially.

## Decision

- Use npm workspaces for the JavaScript application and commit the root
  `package-lock.json`.
- Use uv for Python dependency resolution and commit `apps/api/uv.lock`.
- Pin direct Python dependencies and keep the supported Python range explicit.

## Consequences

- Both application dependency graphs are reproducible from committed lockfiles.
- Developers need Node.js/npm and Python/uv to install and validate the
  respective applications.
- This decision does not select a CI provider, identity provider, or hosting
  provider.
