from decimal import Decimal

from tradeharness.domain.enums import RiskStatus
from tradeharness.domain.policies import RiskPolicy
from tradeharness.risk.engine import RiskEngine

from tests.conftest import make_trade_decision


def policy(symbols=("AAPL",), max_notional="1000", max_orders=5):
    return RiskPolicy(
        allowed_symbols=tuple(symbols),
        max_notional_per_trade=Decimal(max_notional),
        max_orders_per_day=max_orders,
        manual_approval_required=True,
    )


def test_invalid_symbol_is_blocked(store, market_event):
    store.save_market_event(market_event)
    decision = make_trade_decision(symbol="TSLA")
    store.save_decision(decision)

    risk = RiskEngine().evaluate(market_event, decision, policy(), store)

    assert risk.status == RiskStatus.REJECTED
    assert any(result.rule_id == "allowed_symbol" and result.blocking for result in risk.rule_results)


def test_excessive_quantity_is_blocked(store, market_event):
    store.save_market_event(market_event)
    decision = make_trade_decision(quantity="100")
    store.save_decision(decision)

    risk = RiskEngine().evaluate(market_event, decision, policy(max_notional="1000"), store)

    assert risk.status == RiskStatus.REJECTED
    assert any(result.rule_id == "max_notional" and result.blocking for result in risk.rule_results)


def test_kill_switch_blocks_risk_approval(store, market_event):
    store.save_market_event(market_event)
    store.set_setting("kill_switch_enabled", True)
    decision = make_trade_decision()
    store.save_decision(decision)

    risk = RiskEngine().evaluate(market_event, decision, policy(), store)

    assert risk.status == RiskStatus.REJECTED
    assert any(result.rule_id == "kill_switch" and result.blocking for result in risk.rule_results)


def test_max_orders_per_day_is_blocking(store, market_event):
    store.save_market_event(market_event)
    decision = make_trade_decision()
    store.save_decision(decision)
    first_risk = RiskEngine().evaluate(market_event, decision, policy(max_orders=1), store)
    store.save_risk_check(first_risk)
    first_order = RiskEngine().build_staged_order(first_risk)
    assert first_order is not None
    store.save_staged_order(first_order)

    second_decision = make_trade_decision(quantity="1")
    store.save_decision(second_decision)
    risk = RiskEngine().evaluate(market_event, second_decision, policy(max_orders=1), store)

    assert risk.status == RiskStatus.REJECTED
    assert any(result.rule_id == "max_orders_per_day" and result.blocking for result in risk.rule_results)
