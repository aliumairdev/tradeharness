# ADR-0001: Architecture Style

Status: Accepted

Date: 2026-06-28

## Context

TradeHarness must support local CLI workflows, multiple AI providers, future signal sources, future broker adapters, and strict trading safety boundaries.

## Decision

Use ports-and-adapters / hexagonal architecture.

The dependency direction is:

`CLI -> application -> domain and ports <- adapters`

Domain and application layers must not depend on specific AI providers, brokers, storage engines, MCP servers, TradingView, or Typer internals.

## Consequences

- Core policy can be tested without external systems.
- AI and broker integrations remain replaceable.
- Plugin loading can validate implementations against explicit ports.
- More interfaces are required up front, but the safety boundary is clearer.
