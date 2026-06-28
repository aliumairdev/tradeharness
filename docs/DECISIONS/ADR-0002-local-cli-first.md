# ADR-0002: Local CLI First

Status: Accepted

Date: 2026-06-28

## Context

The first version must be safe, deterministic, and auditable without operating a SaaS backend or live broker integration.

## Decision

Build v0.1 as a local CLI with local config, local SQLite persistence, and local audit logs.

## Consequences

- Users can inspect local state.
- Tests can run without external services.
- Future SaaS migration requires replacing store and auth adapters, not rewriting domain logic.
- Multi-user coordination is out of scope for v0.1.
