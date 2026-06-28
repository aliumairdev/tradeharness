# CLI Specification

The executable command is `tradeharness`.

## Commands

### init

`tradeharness init`

Creates local config, data directories, and database if missing. Must not overwrite existing config without confirmation.

### signal file

`tradeharness signal file examples/signals/aapl-buy.json`

Parses a JSON signal file, validates it, stores a market event idempotently, and prints the event ID.

### events

`tradeharness events list`

Lists stored market events.

`tradeharness events show EVENT_ID`

Shows one event.

### decide

`tradeharness decide EVENT_ID --provider manual`

Requests a decision from a provider and stores the validated provider result.

Planned provider values:

- `manual`
- `simulated`
- `codex`
- `claude`

### risk-check

`tradeharness risk-check EVENT_ID`

Runs deterministic risk checks against the latest or specified decision for an event. If approved, stages an order.

### orders

`tradeharness orders list`

Lists staged, approved, rejected, and executed orders.

`tradeharness orders show ORDER_ID`

Shows one order.

`tradeharness orders approve ORDER_ID`

Approves a staged order for execution.

`tradeharness orders reject ORDER_ID`

Rejects a staged order.

### execute

`tradeharness execute ORDER_ID --executor manual-tradingview`

Generates manual TradingView paper instructions for an approved order.

`tradeharness execute ORDER_ID --executor simulated`

Records deterministic simulated execution for tests.

### kill-switch

`tradeharness kill-switch on`

Enables the kill switch.

`tradeharness kill-switch off`

Disables the kill switch.

`tradeharness kill-switch status`

Shows current kill switch state.

### tools

`tradeharness tools list`

Lists registered tools.

`tradeharness tools inspect TOOL_ID`

Shows tool metadata and schemas.

`tradeharness tools run TOOL_ID --input input.json`

Runs a permitted local tool. Stage/execute/admin tools require application-level authorization and are not AI-provider accessible.

### skills

`tradeharness skills list`

Lists registered skills.

`tradeharness skills inspect SKILL_ID`

Shows skill metadata.

`tradeharness skills run SKILL_ID --event-id EVENT_ID --provider manual`

Runs a skill using approved tool permissions.

### config

`tradeharness config show`

Shows effective config with secrets redacted.

### doctor

`tradeharness doctor`

Checks local config, database, plugin loading, and safety settings. It must report that live trading is unavailable in v0.1.

## Output Rules

- Human-readable output by default.
- JSON output may be added with `--json`.
- Errors must explain the failed validation or safety control.
- Commands must not print secrets.
