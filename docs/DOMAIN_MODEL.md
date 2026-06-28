# Domain Model

## Entities

### MarketEvent

Represents an ingested market signal.

Fields:

- `event_id`
- `source_id`
- `source_type`
- `symbol`
- `timeframe`
- `signal_type`
- `side`
- `observed_at`
- `received_at`
- `price`
- `payload_hash`
- `raw_payload_ref`

Rules:

- `event_id` must be deterministic or idempotently stored.
- Duplicate events must not create duplicate orders.

### DecisionResult

Represents a proposal from a decision provider.

Fields:

- `decision_id`
- `event_id`
- `provider_id`
- `action`
- `side`
- `symbol`
- `quantity`
- `order_type`
- `limit_price`
- `stop_loss`
- `take_profit`
- `confidence`
- `rationale`
- `created_at`

Rules:

- A decision is not an order.
- A decision cannot be executed directly.
- A decision must pass strict schema validation before risk checks.

### RiskCheck

Represents deterministic validation of a decision.

Fields:

- `risk_check_id`
- `event_id`
- `decision_id`
- `status`
- `rule_results`
- `approved_order_candidate`
- `created_at`

Rules:

- Any failed blocking rule rejects the decision.
- Approved checks may create an order candidate for staging.

### StagedOrder

Represents a local order candidate after risk approval.

Fields:

- `order_id`
- `event_id`
- `decision_id`
- `risk_check_id`
- `symbol`
- `side`
- `quantity`
- `order_type`
- `limit_price`
- `status`
- `created_at`
- `approved_at`
- `rejected_at`

Rules:

- Only staged orders can be approved.
- Only approved orders can be executed.
- Rejected orders cannot be executed.

### ExecutionResult

Represents manual instruction generation or simulation result.

Fields:

- `execution_id`
- `order_id`
- `executor_id`
- `status`
- `instructions`
- `simulated_fill_price`
- `executed_at`
- `raw_response_ref`

Rules:

- v0.1 has no live broker submission.
- Manual instructions are not proof of actual broker execution.

### AuditEvent

Append-only record of meaningful behavior.

Fields:

- `audit_id`
- `event_type`
- `actor_type`
- `actor_id`
- `correlation_id`
- `subject_type`
- `subject_id`
- `message`
- `metadata`
- `created_at`

## Value Objects

- `Symbol`
- `Timeframe`
- `Money`
- `Quantity`
- `Price`
- `Confidence`
- `PayloadHash`
- `OrderId`
- `EventId`

## Enums

- `SignalSide`: buy, sell.
- `DecisionAction`: trade, no_trade.
- `OrderSide`: buy, sell.
- `OrderType`: market, limit.
- `RiskStatus`: approved, rejected.
- `OrderStatus`: staged, approved, rejected, execution_requested, executed, failed.
- `ToolPermissionLevel`: read, compute, stage, execute, admin.

## Domain Invariants

- A provider proposal is never executable by itself.
- A risk-approved order candidate must be staged before approval.
- An approved staged order is the only input accepted by executors.
- The kill switch blocks staging and execution.
- Live execution adapters are unavailable in v0.1.
