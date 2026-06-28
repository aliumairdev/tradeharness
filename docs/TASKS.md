# Tasks

Status legend: `[ ]` not started, `[~]` in progress, `[x]` done.

## Documentation Foundation

- [x] Inspect repository state.
- [x] Confirm no important files would be overwritten.
- [x] Create `docs/PROJECT_CONTROL.md`.
- [x] Create `docs/RESEARCH_SUMMARY.md`.
- [x] Create `docs/ARCHITECTURE.md`.
- [x] Create `docs/SAFETY_MODEL.md`.
- [x] Create `docs/DEVELOPMENT_PLAN.md`.
- [x] Create `docs/DIRECTORY_STRUCTURE.md`.
- [x] Create `docs/DOMAIN_MODEL.md`.
- [x] Create `docs/PROVIDER_CONTRACTS.md`.
- [x] Create `docs/EXECUTOR_CONTRACTS.md`.
- [x] Create `docs/TOOLS_AND_SKILLS.md`.
- [x] Create `docs/RISK_ENGINE.md`.
- [x] Create `docs/DATA_MODEL.md`.
- [x] Create `docs/CLI_SPEC.md`.
- [x] Create `docs/TESTING_STRATEGY.md`.
- [x] Create ADR files.
- [x] Create `docs/DEVELOPMENT_LOG.md`.

## Next Implementation Tasks

- [x] Add `pyproject.toml`.
- [x] Add README with safety boundary and planned commands.
- [x] Add `.env.example`.
- [x] Add `config.example.yml`.
- [x] Add Makefile.
- [x] Add Python package skeleton.
- [x] Add strict Pydantic schemas.
- [x] Add pure domain models and value objects.
- [x] Add ports/interfaces.
- [x] Add in-memory store for early tests.
- [x] Add SQLite store.
- [x] Decide initial Alembic setup.
- [x] Add JSON file signal ingestion.
- [x] Add manual decision provider.
- [x] Add simulated decision provider.
- [x] Add deterministic risk engine.
- [x] Add risk rules.
- [x] Add order staging, approval, rejection.
- [x] Add manual TradingView executor.
- [x] Add simulated executor.
- [x] Add audit logging.
- [x] Add tools registry and built-in tools.
- [x] Add skills registry and built-in skills.
- [x] Add CLI commands.
- [x] Add unit tests.
- [x] Add integration tests.
- [x] Add contract tests.
- [x] Add safety tests.

## Safety Gates Before v0.1

- [x] Tests prove AI providers cannot execute.
- [x] Tests prove live executor is unavailable.
- [x] Tests prove execute/admin tools are not exposed to providers.
- [x] Tests prove kill switch blocks staging and execution.
- [x] README clearly states v0.1 is not live trading.
- [x] `tradeharness doctor` reports live trading unavailable.

## Deferred/Future Work

- [ ] Add SQLAlchemy adapter if persistence complexity grows.
- [ ] Add Alembic migrations before any non-trivial schema evolution.
- [ ] Implement TradingView webhook ingestion after payload/auth details are verified.
- [ ] Implement read-only TradingView MCP market-context adapter after package behavior is audited.
- [ ] Implement Codex CLI provider beyond guarded stub with strict JSON output validation.
- [ ] Implement Claude Code provider beyond guarded stub with strict JSON output validation.
- [ ] Implement Alpaca paper executor only after core safety tests remain complete and explicit config gates are added.
