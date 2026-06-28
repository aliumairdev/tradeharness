# Architecture

TradeHarness is a local CLI application built around hexagonal architecture. The core policy is deliberately independent of AI vendors, broker APIs, storage engines, and CLI frameworks.

## System Flow

```text
Signal source
  -> CLI command
  -> application use case
  -> domain model and schema validation
  -> event store and audit log
  -> decision provider proposes DecisionResult
  -> risk engine validates DecisionResult
  -> approved order is staged
  -> human approves or rejects
  -> executor prints manual paper instructions or simulates execution
  -> execution result is recorded
```

## Layers

### CLI Layer

The CLI is a driving adapter. It parses arguments, loads settings, invokes application use cases, and renders output. Typer is the planned CLI framework because it uses Python type hints, supports command groups, and generates help output from command signatures.

The CLI must not contain risk rules, provider-specific prompting, persistence logic, or broker logic.

### Application Layer

Application services orchestrate workflows:

- ingest a signal
- build decision context
- request a provider decision
- validate the decision
- run risk checks
- stage an order
- approve or reject an order
- execute an approved order
- reconcile local records
- run a skill

The application layer owns transaction boundaries and dependency wiring through ports.

### Domain Layer

The domain layer contains pure business models, value objects, enums, errors, and policies. It must be testable without a database, network, subprocess, AI provider, Typer, or environment variables.

### Ports

Ports define protocols for external capabilities:

- `DecisionProvider`
- `Executor`
- `MarketContextProvider`
- `SignalSource`
- `EventStore`
- `AuditLog`
- `Tool`
- `Skill`
- `Clock`

Adapters implement ports.

### Adapters and Infrastructure

Adapters connect the application to external systems:

- JSON signal files.
- TradingView webhooks later.
- Manual, simulated, Codex CLI, Claude Code, OpenAI API, and Anthropic API decision providers.
- Manual TradingView and simulated executors.
- SQLite and memory stores.
- JSONL and SQLite audit logs.
- Package entry-point plugin discovery.
- Optional MCP market-context bridges.

## Dependency Direction

Allowed:

- CLI depends on application.
- Application depends on domain and ports.
- Adapters depend on ports, domain schemas, and infrastructure.
- Infrastructure may depend on SQLAlchemy, Alembic, Typer settings helpers, subprocess runners, and filesystem path helpers.

Forbidden:

- Domain importing adapters or infrastructure.
- Application importing Typer internals.
- Risk engine importing AI provider code.
- Decision providers importing executor implementations.
- AI providers receiving executor, broker, admin, or unrestricted tool access.

## Plugin Model

Built-in adapters are regular modules. Third-party adapters are discovered through Python package entry points. The Python Packaging User Guide defines entry points as package metadata that installed distributions advertise for discovery, and the standard library `importlib.metadata` exposes those entry points at runtime.

Planned groups:

- `tradeharness.decision_providers`
- `tradeharness.executors`
- `tradeharness.market_context`
- `tradeharness.signal_sources`
- `tradeharness.tools`
- `tradeharness.skills`

Plugin objects must be validated against their port contracts before use.

## Local-First SaaS Path

The v0.1 store is local SQLite. The domain, application ports, and audit model should not assume SQLite-specific behavior. A future SaaS version can replace local adapters with service-backed stores and remote authorization while keeping the same core use cases.

## Research Notes

- Typer is appropriate for command groups and typed CLI surfaces.
- Pydantic strict mode is required at schema boundaries because coercion is unsafe for trading inputs.
- SQLAlchemy is appropriate for SQLite persistence, but SQLite foreign keys require explicit enabling.
- Alembic is appropriate once database schema evolution begins; the first implementation may use SQLAlchemy metadata creation only if migrations are deferred and documented.
- MCP can be useful for market context, but MCP tools must be least-privilege and treated as untrusted external adapters.
- TradingView MCP projects are community tools, not official TradingView APIs. They may use undocumented interfaces. v0.1 must not depend on them.
