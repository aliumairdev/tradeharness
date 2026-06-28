# Directory Structure

Planned structure:

```text
tradeharness/
  pyproject.toml
  README.md
  .env.example
  config.example.yml
  Makefile
  docs/
    PROJECT_CONTROL.md
    ARCHITECTURE.md
    SAFETY_MODEL.md
    DEVELOPMENT_PLAN.md
    DIRECTORY_STRUCTURE.md
    DOMAIN_MODEL.md
    PROVIDER_CONTRACTS.md
    EXECUTOR_CONTRACTS.md
    TOOLS_AND_SKILLS.md
    RISK_ENGINE.md
    DATA_MODEL.md
    CLI_SPEC.md
    TESTING_STRATEGY.md
    TASKS.md
    DEVELOPMENT_LOG.md
    DECISIONS/
  tradeharness/
    cli/
      app.py
      commands/
    domain/
    application/
    ports/
    adapters/
      decision_providers/
      signal_sources/
      market_context/
      executors/
      stores/
      audit/
    tools/
      builtin/
    skills/
      builtin/
    infrastructure/
      db/
        migrations/
    schemas/
    risk/
      rules/
    prompts/
    utils/
  examples/
    signals/
    configs/
  tests/
    unit/
    integration/
    contract/
    safety/
  scripts/
```

## Folder Responsibilities

- `docs/`: project control, architecture, safety, plans, and ADRs.
- `tradeharness/cli/`: Typer command definitions and terminal rendering only.
- `tradeharness/domain/`: pure domain entities, value objects, enums, errors, and policies.
- `tradeharness/application/`: use cases and workflow orchestration.
- `tradeharness/ports/`: protocols/interfaces implemented by adapters.
- `tradeharness/adapters/`: provider, executor, signal-source, market-context, store, and audit implementations.
- `tradeharness/tools/`: tool registry, runner, permission model, schemas, and built-in tools.
- `tradeharness/skills/`: skill registry, loader, runner, schemas, and built-in skills.
- `tradeharness/infrastructure/`: settings, paths, logging, plugin loading, security, and database plumbing.
- `tradeharness/schemas/`: strict external/input/output Pydantic models.
- `tradeharness/risk/`: deterministic risk engine and rules.
- `tradeharness/prompts/`: provider prompts and output contracts.
- `tradeharness/utils/`: small framework-independent helpers.
- `examples/`: sample signals and configs.
- `tests/`: unit, integration, contract, and safety tests.
- `scripts/`: developer scripts only.

## Documentation-First Rule

Implementation directories should be created only after this documentation foundation is complete and reviewed for alignment with `docs/PROJECT_CONTROL.md`.
