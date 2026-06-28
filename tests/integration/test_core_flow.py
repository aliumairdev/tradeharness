from pathlib import Path

from tradeharness.adapters.decision_providers.manual import SimulatedDecisionProvider
from tradeharness.adapters.executors.manual_tradingview import ManualTradingViewExecutor
from tradeharness.adapters.signal_sources.json_file import JsonFileSignalSource
from tradeharness.application.approve_order import approve_order
from tradeharness.application.execute_order import execute_order
from tradeharness.application.ingest_signal import ingest_signal_file
from tradeharness.application.kill_switch import set_kill_switch
from tradeharness.application.request_decision import request_decision
from tradeharness.application.run_risk_checks import run_risk_checks
from tradeharness.domain.errors import SafetyError
from tradeharness.schemas.config import RiskConfig


def test_json_signal_to_manual_tradingview_instructions(store, audit):
    event = ingest_signal_file(Path("examples/signals/aapl-buy.json"), JsonFileSignalSource(), store, audit)
    decision = request_decision(event.event_id, SimulatedDecisionProvider(), store, audit)
    risk, order = run_risk_checks(event.event_id, RiskConfig(), store, audit)

    assert decision.provider_id == "simulated"
    assert order is not None

    approved = approve_order(order.order_id, store, audit)
    result = execute_order(approved.order_id, ManualTradingViewExecutor(), store, audit)

    assert "Manual TradingView paper execution instructions" in result.instructions
    assert "Do not use a live brokerage account" in result.instructions


def test_kill_switch_blocks_execution(store, audit):
    event = ingest_signal_file(Path("examples/signals/aapl-buy.json"), JsonFileSignalSource(), store, audit)
    request_decision(event.event_id, SimulatedDecisionProvider(), store, audit)
    _risk, order = run_risk_checks(event.event_id, RiskConfig(), store, audit)
    assert order is not None
    approve_order(order.order_id, store, audit)
    set_kill_switch(True, store, audit)

    try:
        execute_order(order.order_id, ManualTradingViewExecutor(), store, audit)
    except SafetyError as error:
        assert "kill switch" in str(error)
    else:
        raise AssertionError("kill switch should block execution")

