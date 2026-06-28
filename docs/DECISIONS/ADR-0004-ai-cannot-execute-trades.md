# ADR-0004: AI Cannot Execute Trades

Status: Accepted

Date: 2026-06-28

## Context

AI providers are probabilistic and may be exposed to prompt injection, tool misuse, or malformed context. Trading execution requires deterministic safety controls.

## Decision

AI providers may propose decisions only. They cannot stage, approve, reject, execute, or administer trading controls.

The risk engine is the only component that can approve a decision for staging. Executors accept only approved staged orders.

## Consequences

- AI output cannot bypass risk checks.
- Tool permissions must hide stage/execute/admin tools from provider sessions.
- Safety tests must prove direct execution paths are unavailable.
- This limits automation speed, intentionally, to preserve auditability and control.
