import pytest

from tradeharness.adapters.decision_providers.claude_cli import ClaudeCliDecisionProvider
from tradeharness.adapters.decision_providers.codex_cli import CodexCliDecisionProvider
from tradeharness.adapters.executors.alpaca_paper import AlpacaPaperExecutor
from tradeharness.adapters.executors.manual_tradingview import ManualTradingViewExecutor
from tradeharness.domain.errors import ProviderUnavailableError, SafetyError
from tradeharness.infrastructure.security import ai_can_access_tool
from tradeharness.tools.registry import ToolRegistry


def test_optional_ai_providers_are_disabled_by_default(market_event):
    from tradeharness.application.build_context import build_decision_context

    context = build_decision_context(market_event)
    for provider in [CodexCliDecisionProvider(), ClaudeCliDecisionProvider()]:
        with pytest.raises(ProviderUnavailableError):
            provider.decide(context)


def test_ai_visible_tools_exclude_stage_execute_admin():
    registry = ToolRegistry()

    assert all(ai_can_access_tool(tool.permission_level) for tool in registry.ai_visible_tools())
    assert "orders.stage_order" not in {tool.tool_id for tool in registry.ai_visible_tools()}
    assert "journal.create_trade_note" not in {tool.tool_id for tool in registry.ai_visible_tools()}


def test_unapproved_order_cannot_execute(store, market_event):
    from tradeharness.domain.policies import RiskPolicy
    from tradeharness.risk.engine import RiskEngine
    from tests.conftest import make_trade_decision
    from decimal import Decimal

    store.save_market_event(market_event)
    decision = make_trade_decision()
    store.save_decision(decision)
    risk = RiskEngine().evaluate(market_event, decision, RiskPolicy(("AAPL",), Decimal("1000"), 5), store)
    order = RiskEngine().build_staged_order(risk)
    assert order is not None

    with pytest.raises(SafetyError):
        ManualTradingViewExecutor().execute(order)


def test_live_executor_is_unavailable_in_v0_1():
    with pytest.raises(ProviderUnavailableError):
        AlpacaPaperExecutor().execute(object())

