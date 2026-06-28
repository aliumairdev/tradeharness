# ADR-0003: Agent-Agnostic Providers

Status: Accepted

Date: 2026-06-28

## Context

Decision providers may include manual input, Codex CLI, Claude Code, OpenAI API, Anthropic API, or future local models.

## Decision

Represent all decision sources behind a `DecisionProvider` port returning a validated `DecisionResult`.

Provider-specific prompts, subprocess calls, API clients, and output parsing belong in adapters.

## Consequences

- Providers can be swapped without changing risk or execution logic.
- Contract tests can apply to every provider.
- Provider output is always treated as untrusted until strict validation passes.
