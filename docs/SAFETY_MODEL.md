# Safety Model

Live trading is disabled in v0.1 and must not be implemented in v0.1.

## Core Invariant

AI proposes. Risk engine decides. Executor submits or generates manual instructions. Database records everything.

An AI provider can only propose a `DecisionResult`. It cannot:

- execute trades
- directly create broker orders
- approve orders
- disable risk rules
- bypass the event store
- write broker credentials
- receive execute/admin tools

## Trust Boundaries

### Untrusted Inputs

- JSON signal files.
- Future TradingView webhook payloads.
- AI provider responses.
- MCP market-context results.
- Plugin-provided tools, skills, providers, and executors.
- Environment variables and local config files until validated.

### Trusted Deterministic Controls

- Strict schemas.
- Domain invariants.
- Risk rules.
- Tool permission checks.
- Order approval state machine.
- Kill switch.
- Audit log.

## Permission Levels

Tools declare one permission level:

- `read`: observe data only.
- `compute`: perform deterministic local calculations.
- `stage`: create local staged records, never submit orders.
- `execute`: submit or simulate an approved order.
- `admin`: change global safety state such as the kill switch.

AI providers may use or request only `read` and `compute` tools in v0.1.

## Execution Boundary

Executors accept only approved staged orders. They do not accept raw AI decisions or raw signals.

v0.1 executors:

- `manual-tradingview`: prints clear paper-trading instructions for a human to enter manually in TradingView paper trading.
- `simulated`: records a deterministic local simulated execution result for tests.

Future executors such as Alpaca paper or CCXT remain adapters and must be disabled by default.

## Audit Requirements

Every material event must be recorded:

- signal ingestion
- duplicate detection result
- decision request
- provider response
- schema validation failure
- risk check result
- order staged
- order approved or rejected
- execution requested
- execution result
- kill switch changes
- tool or skill run

Audit records must never include secrets.

## Emergency Controls

The kill switch blocks order staging and execution. It must not block read-only inspection commands. The kill switch state must be persisted and auditable.

## Security References

OWASP AI Agent Security recommends least-privilege tool access, explicit authorization for sensitive operations, tool scoping, and separate tool sets for different trust levels. MCP security guidance similarly emphasizes explicit user consent, least privilege, and careful tool authorization. TradeHarness applies those principles by withholding stage, execute, and admin tools from AI providers.
