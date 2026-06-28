# Executor Contracts

Executors operate only on approved staged orders.

## Executor Port

```python
class Executor(Protocol):
    @property
    def executor_id(self) -> str: ...

    def execute(self, approved_order: ApprovedOrder) -> ExecutionResult: ...
```

## Required Behavior

- Reject unapproved orders.
- Respect the kill switch.
- Record execution attempts.
- Return an `ExecutionResult`.
- Never accept raw signals or AI decisions.
- Never read broker credentials from the database.

## v0.1 Executors

### manual-tradingview

Generates human-readable TradingView paper trading instructions. It must clearly state:

- symbol
- side
- quantity
- order type
- limit price if applicable
- stop loss and take profit if present
- this is manual paper execution only

It does not know whether the human actually placed the trade.

### simulated

Creates deterministic local execution results for tests. It must not connect to a broker.

## Future Executors

### alpaca-paper

Future adapter only. If added later, it must be paper-only, disabled by default, and protected by explicit config.

### ccxt

Future adapter only. Must remain disabled until a later version adds proper broker safety design.

### real-broker

Out of scope for v0.1.

## Executor Contract Tests

Every executor must prove:

- `executor_id` is stable.
- `execute()` returns `ExecutionResult`.
- unapproved orders are rejected.
- kill switch blocks execution.
- live executors are unavailable in v0.1.
