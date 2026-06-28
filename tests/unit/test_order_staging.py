from tradeharness.application.run_risk_checks import run_risk_checks
from tradeharness.domain.enums import OrderStatus, RiskStatus
from tradeharness.schemas.config import RiskConfig

from tests.conftest import make_trade_decision


def test_risk_approval_stages_order(store, audit, market_event):
    store.save_market_event(market_event)
    store.save_decision(make_trade_decision())

    risk, order = run_risk_checks(market_event.event_id, RiskConfig(), store, audit)

    assert risk.status == RiskStatus.APPROVED
    assert order is not None
    assert order.status == OrderStatus.STAGED


def test_market_event_save_is_idempotent(store, market_event):
    first = store.save_market_event(market_event)
    second = store.save_market_event(market_event)

    assert first.event_id == second.event_id
    assert len(store.list_events()) == 1


def test_duplicate_event_detection_blocks_second_order(store, audit, market_event):
    store.save_market_event(market_event)
    store.save_decision(make_trade_decision())
    first_risk, first_order = run_risk_checks(market_event.event_id, RiskConfig(), store, audit)
    assert first_order is not None

    second_risk, second_order = run_risk_checks(market_event.event_id, RiskConfig(), store, audit)

    assert first_risk.status.value == "approved"
    assert second_risk.status.value == "rejected"
    assert second_order is None
