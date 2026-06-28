from tradeharness.adapters.decision_providers.manual import ManualDecisionProvider, SimulatedDecisionProvider
from tradeharness.adapters.executors.manual_tradingview import ManualTradingViewExecutor
from tradeharness.adapters.executors.simulated import SimulatedExecutor
from tradeharness.application.build_context import build_decision_context
from tradeharness.domain.enums import DecisionAction, OrderSide, OrderStatus, OrderType
from tradeharness.domain.models import DecisionResult, ExecutionResult
from tradeharness.tools.registry import ToolRegistry
from tradeharness.skills.registry import SkillRegistry


def test_decision_providers_return_decision_result(market_event):
    context = build_decision_context(market_event)
    providers = [
        ManualDecisionProvider(),
        SimulatedDecisionProvider(),
    ]

    for provider in providers:
        result = provider.decide(context)
        assert isinstance(result, DecisionResult)
        assert provider.provider_id


def test_executors_return_execution_result_after_approval(market_event):
    from tests.conftest import make_trade_decision
    from tradeharness.risk.engine import RiskEngine
    from tradeharness.domain.policies import RiskPolicy
    from decimal import Decimal
    from tradeharness.adapters.stores.memory import MemoryEventStore

    store = MemoryEventStore()
    store.initialize()
    store.save_market_event(market_event)
    decision = make_trade_decision()
    store.save_decision(decision)
    risk = RiskEngine().evaluate(
        market_event,
        decision,
        RiskPolicy(("AAPL",), Decimal("1000"), 5),
        store,
    )
    store.save_risk_check(risk)
    order = RiskEngine().build_staged_order(risk)
    assert order is not None
    order = store.save_staged_order(order)
    approved = store.update_order_status(order.order_id, OrderStatus.APPROVED)

    for executor in [ManualTradingViewExecutor(), SimulatedExecutor()]:
        result = executor.execute(approved)
        assert isinstance(result, ExecutionResult)
        assert executor.executor_id


def test_tools_declare_permission_and_schemas():
    for tool in ToolRegistry().list():
        assert tool.permission_level
        assert isinstance(tool.input_schema, dict)
        assert isinstance(tool.output_schema, dict)


def test_skills_declare_allowed_tools_and_output_schema():
    for skill in SkillRegistry().list():
        assert isinstance(skill.allowed_tools, list)
        assert isinstance(skill.forbidden_tools, list)
        assert isinstance(skill.output_schema, dict)
