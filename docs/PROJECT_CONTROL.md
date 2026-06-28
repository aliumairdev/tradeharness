# TradeHarness Project Control

Last updated: 2026-06-28 16:38 PKT

This file is the source of truth for every development session. Start here before changing code or documentation.

## Repository Assessment

The working directory `/Users/mrumair/work/tradeharness` was empty and was not a Git repository at inspection time. No existing project files were overwritten. The first project artifact is this documentation foundation under `docs/`.

## Product Boundary

TradeHarness is a local-first CLI for deterministic, auditable AI-assisted trading workflows. Version 0.1 is not a live trading bot.

The invariant is:

1. AI proposes.
2. The deterministic risk engine decides.
3. Executors submit only approved orders or generate manual instructions.
4. The database and audit log record every material event.

No decision provider may execute a trade, bypass risk checks, mutate broker state, or receive execute/admin tools in v0.1.

## Version 0.1 Scope

In scope:

- Local Python package and Typer CLI.
- Strict Pydantic input/output schemas.
- SQLite persistence through repository-style adapters.
- JSON file signal ingestion.
- Idempotent market event storage.
- Manual and simulated decision providers.
- Optional Codex CLI and Claude Code provider stubs behind explicit configuration.
- Deterministic risk engine.
- Order staging, approval, rejection, and local execution records.
- Manual TradingView paper-execution instructions.
- Simulated executor for tests.
- JSONL and/or SQLite audit trail.
- Built-in tools and skills registries with permission controls.
- Unit, integration, contract, and safety tests.

Out of scope for v0.1:

- Live trading.
- Real-money broker order submission.
- Direct AI execution.
- Alpaca live trading, CCXT live trading, or broker credential storage.
- Exposing stage/execute/admin tools to AI providers.

## Architecture Rule

Use ports-and-adapters:

`CLI layer -> application use cases -> domain models -> ports/interfaces -> adapters/plugins`

Domain and application layers must not depend on Codex, Claude, OpenAI, Anthropic, TradingView, Alpaca, CCXT, SQLite internals, or Typer command internals. Those integrations belong in adapters and infrastructure.

## Required Session Workflow

Before implementation or behavior changes:

1. Read this file.
2. Read `docs/TASKS.md`.
3. Check `docs/DEVELOPMENT_LOG.md`.
4. Confirm current scope is not live trading.
5. Update tasks and the development log after meaningful changes.

## Research Baseline

The documentation foundation uses these current references:

- Typer official docs for type-hint-based Python CLI design: https://typer.tiangolo.com/
- Python Packaging entry points and `importlib.metadata` for plugin discovery: https://packaging.python.org/specifications/entry-points/ and https://docs.python.org/3/library/importlib.metadata.html
- Pydantic strict mode and model config: https://docs.pydantic.dev/latest/concepts/strict_mode/ and https://docs.pydantic.dev/latest/api/config/
- SQLAlchemy and SQLite engine/dialect docs: https://docs.sqlalchemy.org/ and https://docs.sqlalchemy.org/en/latest/dialects/sqlite.html
- Alembic migration docs: https://alembic.sqlalchemy.org/
- MCP specification and security best practices: https://modelcontextprotocol.io/specification/2025-03-26 and https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices
- OpenAI Structured Outputs and Codex CLI docs: https://developers.openai.com/api/docs/guides/structured-outputs and https://developers.openai.com/codex/cli
- Anthropic Claude Code CLI and MCP docs: https://docs.anthropic.com/en/docs/claude-code/cli-reference and https://docs.anthropic.com/en/docs/claude-code/mcp
- TradingView webhook alert docs: https://www.tradingview.com/support/solutions/43000529348-how-to-configure-webhook-alerts/
- OWASP AI Agent Security Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- SEC market access risk control summary: https://www.sec.gov/rules-regulations/staff-guidance/trading-markets-frequently-asked-questions/divisionsmarketregfaq-0
- Alistair Cockburn's original hexagonal architecture article: https://alistair.cockburn.us/hexagonal-architecture

## Current Status

Status: v0.1 local CLI implementation in progress with tests passing.

Next milestone: completion audit against every requested v0.1 requirement and any remaining command coverage gaps.
