# TradeHarness

TradeHarness is a safety-first local CLI harness for AI-assisted trading decisions. It is not a live trading bot.

The v0.1 invariant:

1. AI proposes.
2. The deterministic risk engine decides.
3. Executors generate manual paper instructions or simulate execution only for approved staged orders.
4. Local storage and audit logs record material events.

Live trading and real broker order submission are not implemented in v0.1.

## Install for Development

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Basic Flow

```bash
tradeharness init
tradeharness signal file examples/signals/aapl-buy.json
tradeharness events list
tradeharness decide EVENT_ID --provider simulated
tradeharness risk-check EVENT_ID
tradeharness orders list
tradeharness orders approve ORDER_ID
tradeharness execute ORDER_ID --executor manual-tradingview
```

## Safety Commands

```bash
tradeharness kill-switch on
tradeharness kill-switch status
tradeharness doctor
```

`tradeharness doctor` reports that live trading is unavailable in v0.1.

