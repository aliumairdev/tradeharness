# Data Model

v0.1 uses local SQLite through the Python standard library `sqlite3` adapter. SQLite foreign keys are explicitly enabled by the infrastructure adapter. SQLAlchemy remains a researched option for a future adapter if the schema or query layer grows beyond the current local-first needs.

## Tables

### market_events

- `id`
- `event_id` unique
- `source_id`
- `source_type`
- `symbol`
- `timeframe`
- `signal_type`
- `side`
- `observed_at`
- `received_at`
- `price`
- `payload_hash` unique or indexed
- `raw_payload_json`
- `created_at`

### decisions

- `id`
- `decision_id` unique
- `event_id` foreign key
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
- `raw_response_json`
- `created_at`

### risk_checks

- `id`
- `risk_check_id` unique
- `event_id` foreign key
- `decision_id` foreign key
- `status`
- `rule_results_json`
- `approved_order_candidate_json`
- `config_snapshot_json`
- `created_at`

### orders

- `id`
- `order_id` unique
- `event_id` foreign key
- `decision_id` foreign key
- `risk_check_id` foreign key
- `symbol`
- `side`
- `quantity`
- `order_type`
- `limit_price`
- `stop_loss`
- `take_profit`
- `status`
- `created_at`
- `approved_at`
- `rejected_at`
- `status_reason`

### executions

- `id`
- `execution_id` unique
- `order_id` foreign key
- `executor_id`
- `status`
- `instructions`
- `simulated_fill_price`
- `raw_response_json`
- `executed_at`
- `created_at`

### audit_events

- `id`
- `audit_id` unique
- `event_type`
- `actor_type`
- `actor_id`
- `correlation_id`
- `subject_type`
- `subject_id`
- `message`
- `metadata_json`
- `created_at`

### settings

- `key` primary key
- `value_json`
- `updated_at`

### tool_runs

- `id`
- `tool_run_id` unique
- `tool_id`
- `permission_level`
- `actor_type`
- `actor_id`
- `input_json`
- `output_json`
- `status`
- `created_at`

### skill_runs

- `id`
- `skill_run_id` unique
- `skill_id`
- `actor_type`
- `actor_id`
- `context_json`
- `output_json`
- `status`
- `created_at`

## Migration Plan

Alembic is deferred in v0.1 because the first implementation uses a compact stdlib SQLite adapter and creates the local schema directly. If SQLAlchemy is introduced later, Alembic should be added before schema evolution becomes significant.

## Secret Handling

Broker API keys and provider API keys must not be stored in SQLite. They may be read from environment variables or local secret files later, but v0.1 should avoid broker credentials entirely.
