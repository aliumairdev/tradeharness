# Risk Engine

The risk engine is deterministic and rule-based. It is the only component that decides whether a provider proposal can become a staged order.

## Inputs

- validated `MarketEvent`
- validated `DecisionResult`
- current config
- event/order history
- kill switch state
- clock

## Output

`RiskCheck` with:

- approved or rejected status
- per-rule results
- blocking reasons
- approved order candidate if all blocking rules pass

## v0.1 Rules

### allowed_symbol

Reject if the decision symbol is not in configured `allowed_symbols`.

### max_notional

Reject if `quantity * price` exceeds `max_notional_per_trade`.

### max_orders_per_day

Reject if the approved/staged/executed order count for the day exceeds configured limit.

### duplicate_signal

Reject if the market event was already processed into a decision or order.

### kill_switch

Reject staging and execution when the kill switch is on.

### manual_approval

Require a human approval step before execution.

## Rule Result Shape

Each rule returns:

- `rule_id`
- `status`: passed, failed, skipped
- `blocking`: true or false
- `message`
- `metadata`

## Design Rules

- Rules must be pure where possible.
- Rules that need storage read through ports.
- A failed blocking rule rejects the decision.
- Non-blocking warnings may be recorded but cannot silently override blocking failures.
- Risk checks are auditable.

## Audit Controls

Every risk check records:

- config snapshot or config version
- rule IDs and outcomes
- input decision ID
- event ID
- timestamp

## Regulatory-Inspired Controls

SEC market access guidance describes documented risk management controls designed to limit financial exposure and support compliance. TradeHarness is not a broker and v0.1 does not access markets directly, but it adopts the same design posture: pre-trade checks, documented limits, auditability, and explicit control boundaries.
