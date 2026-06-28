# Research Summary

Last researched: 2026-06-28

## Python CLI Architecture

Use a thin CLI layer that delegates to application use cases. Typer is preferred for v0.1 because its official documentation is type-hint-centered and supports command groups suitable for the planned command surface. Click remains a mature alternative, but Typer aligns better with strict typed command signatures and readable command implementations.

Reference: https://typer.tiangolo.com/

## Strict Schemas

Use Pydantic v2 strict mode at all external boundaries: JSON signal input, provider output, config, tool input/output, and skill output. Pydantic's strict mode reduces type coercion, which is important for safety-critical fields such as quantity, price, symbol, side, and order type.

References:

- https://docs.pydantic.dev/latest/concepts/strict_mode/
- https://docs.pydantic.dev/latest/api/config/

## Persistence

Use SQLAlchemy with SQLite for local-first persistence. SQLAlchemy documents SQLite-specific behavior, including URL formats and foreign key requirements. The infrastructure adapter must enable SQLite foreign keys explicitly.

References:

- https://docs.sqlalchemy.org/
- https://docs.sqlalchemy.org/en/latest/dialects/sqlite.html

## Migrations

Alembic is the standard migration tool for SQLAlchemy projects. It should be introduced before schema evolution becomes significant. v0.1 may begin with SQLAlchemy metadata creation only if migrations remain a tracked task.

Reference: https://alembic.sqlalchemy.org/

## Ports and Adapters

Alistair Cockburn's hexagonal architecture keeps application logic independent from external drivers and driven systems. TradeHarness should use this to keep the deterministic core independent of Typer, AI providers, brokers, TradingView, MCP, and SQLite internals.

Reference: https://alistair.cockburn.us/hexagonal-architecture

## Python Plugin Systems

Python package entry points are the right v0.1 extension mechanism for installed provider, executor, tool, and skill plugins. The Python Packaging User Guide defines entry points, and the standard library `importlib.metadata` exposes discovery APIs.

References:

- https://packaging.python.org/specifications/entry-points/
- https://docs.python.org/3/library/importlib.metadata.html

## MCP Tools and Security

MCP standardizes connections between AI applications and external data/tools, but MCP tools are still an external trust boundary. MCP security guidance and OWASP AI Agent Security both support least privilege, tool scoping, and explicit authorization. TradeHarness should expose only read/compute tools to AI providers in v0.1.

References:

- https://modelcontextprotocol.io/specification/2025-03-26
- https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices
- https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

## Codex CLI Integration

OpenAI documents Codex CLI as a local terminal coding agent and `codex exec` as non-interactive mode. For TradeHarness, Codex can only be an optional decision-provider adapter or stub. It must run behind explicit config, receive constrained prompts, and return strict JSON that is validated as a proposal.

References:

- https://developers.openai.com/codex/cli
- https://developers.openai.com/codex/noninteractive
- https://developers.openai.com/codex/cli/reference

## Claude Code CLI and MCP Integration

Anthropic documents Claude Code as a terminal CLI and documents MCP integration. For TradeHarness, Claude Code can only be an optional decision-provider adapter or stub. It must not receive stage/execute/admin tools and must return strict provider output for validation.

References:

- https://docs.anthropic.com/en/docs/claude-code/overview
- https://docs.anthropic.com/en/docs/claude-code/cli-reference
- https://docs.anthropic.com/en/docs/claude-code/mcp

## OpenAI Structured Outputs

OpenAI Structured Outputs enforce model responses against a supplied JSON Schema. This is appropriate for future OpenAI API provider adapters, but schema conformance still does not replace deterministic risk checks.

Reference: https://developers.openai.com/api/docs/guides/structured-outputs

## TradingView Webhooks

TradingView webhook alerts send HTTP POST requests with the alert message in the request body. Webhook ingestion should therefore be treated as untrusted external input and validated with the same strict signal schema as local JSON files.

Reference: https://www.tradingview.com/support/solutions/43000529348-how-to-configure-webhook-alerts/

## TradingView MCP Community Tools

Community TradingView MCP tools exist, but they are not official TradingView APIs. Some projects state they rely on undocumented internal TradingView APIs or local desktop/debug interfaces. TradeHarness should treat any TradingView MCP integration as optional, read-only market context, disabled by default, and unsuitable for execution.

Example references:

- https://github.com/tradesdontlie/tradingview-mcp
- https://github.com/atilaahmettaner/tradingview-mcp

## Safe Trading System Architecture

Trading systems should use documented risk controls, pre-trade limits, audit logs, and emergency controls. SEC market access guidance is broker-focused, but its themes map well to TradeHarness: limit financial exposure, document controls, and enforce controls before orders can reach execution.

References:

- https://www.sec.gov/rules-regulations/staff-guidance/trading-markets-frequently-asked-questions/divisionsmarketregfaq-0
- https://www.nist.gov/itl/ai-risk-management-framework

## Local-First and SaaS Migration

Local-first v0.1 keeps safety and auditability simple. Ports-and-adapters keeps a future SaaS migration viable by allowing store, auth, audit, and provider adapters to change without changing core domain policy.

## Unknowns to Re-Verify Later

- Current Codex CLI flags and output formats before implementing the adapter.
- Current Claude Code non-interactive behavior and MCP allowlist controls before implementing the adapter.
- TradingView webhook payload limits and authentication options before adding webhook ingestion.
- Any community TradingView MCP package behavior before allowing it even as read-only context.
