# ADR-0005: Tools and Skills Design

Status: Accepted

Date: 2026-06-28

## Context

TradeHarness should support plugin-friendly tools and skills while preventing tool access from becoming an execution bypass.

## Decision

Tools and skills are explicit extension points with schemas, permissions, and contract tests.

Tools use permission levels:

- read
- compute
- stage
- execute
- admin

AI providers may receive only read and compute tools in v0.1.

## Consequences

- Built-in and plugin tools share one permission model.
- Skills can orchestrate permitted tools but cannot override forbidden tools.
- MCP market-context integrations can be added later as read-only adapters.
- Stage, execute, and admin capabilities require application-level authorization outside provider sessions.
