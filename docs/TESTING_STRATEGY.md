# Testing Strategy

Testing must prove safety invariants, not just happy paths.

## Unit Tests

Required:

- risk rules
- decision schema validation
- signal schema validation
- order staging
- kill switch
- duplicate event detection

Unit tests should not require network, subprocess AI providers, or persistent external state.

## Integration Tests

Required:

- JSON signal -> decision -> risk -> staged order
- staged order -> approval -> manual TradingView instructions
- kill switch blocks execution

Integration tests may use temporary SQLite databases and local filesystem fixtures.

## Contract Tests

Required:

- every decision provider returns `DecisionResult`
- every executor returns `ExecutionResult`
- every tool declares permission level and schemas
- every skill declares allowed tools and output schema
- plugin-loaded implementations satisfy the same contracts

## Safety Tests

Required:

- AI decision cannot execute directly
- invalid symbol is blocked
- excessive quantity is blocked
- duplicate signal is blocked
- live executor is unavailable in v0.1
- execute/admin tools are not exposed to AI providers
- kill switch blocks staging and execution

## Test Data

Examples should include:

- `examples/signals/aapl-buy.json`
- `examples/signals/btc-buy.json`
- `examples/signals/spy-sell.json`
- local and paper config examples

## CI Target

Initial local gate:

```text
python -m pytest
```

Later gates may add:

```text
ruff check .
ruff format --check .
mypy tradeharness
```

## Determinism

Tests must avoid real market data, real broker accounts, and live AI calls unless explicitly marked as manual/integration experiments. Provider stubs and simulated executors should cover deterministic automated tests.
