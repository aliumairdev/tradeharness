# Development Plan

## Phase 0: Repository Foundation

- Confirm empty or existing repo state.
- Create documentation foundation.
- Record initial development log entry.

## Phase 1: Architecture Documentation

- Define project control, architecture, safety model, domain model, contracts, data model, risk engine, CLI spec, testing strategy, tools and skills, directory structure, ADRs, and task checklist.
- Stop before implementation.

## Phase 2: Python Package Skeleton

- Add `pyproject.toml`, README, `.env.example`, `config.example.yml`, and Makefile.
- Add package directories without deep behavior.
- Configure pytest, ruff, mypy or pyright if selected.
- Add basic CLI entry point.

## Phase 3: Core Schemas and Domain

- Add strict Pydantic schemas for signals, decisions, orders, risk checks, config, tools, and skills.
- Add domain entities, value objects, enums, and errors.
- Add schema validation and unit tests.

## Phase 4: Persistence and Audit

- Add SQLite store adapter.
- Add JSONL and/or SQLite audit adapter.
- Decide whether Alembic migrations are required immediately.
- Add idempotent event storage tests.

## Phase 5: Signal to Decision Flow

- Implement JSON file signal ingestion.
- Implement manual and simulated decision providers.
- Add context building.
- Add contract tests for providers.

## Phase 6: Risk Engine and Staging

- Implement deterministic risk engine.
- Add rules for allowed symbol, max notional, max orders per day, duplicate signal, kill switch, and manual approval.
- Implement order staging.
- Add unit and safety tests.

## Phase 7: Approval and Execution

- Implement approval and rejection use cases.
- Implement manual TradingView paper executor.
- Implement simulated executor.
- Add execution safety tests.

## Phase 8: Tools and Skills

- Implement registries, permission checks, built-in tools, and built-in skills.
- Ensure AI provider sessions only receive read/compute tools.
- Add contract and safety tests.

## Phase 9: Optional Provider Stubs

- Add Codex CLI and Claude Code stubs behind explicit flags.
- Add subprocess isolation and strict output validation.
- Do not expose filesystem mutation or execution tools to trading decisions.

## Phase 10: Documentation and Release Hardening

- Update README with CLI commands.
- Run complete test suite.
- Verify live trading remains unavailable.
- Prepare v0.1 notes.
