from decimal import Decimal

from tradeharness.domain.models import RiskCheck, StagedOrder
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.audit_log import AuditLog
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.engine import RiskEngine
from tradeharness.schemas.config import RiskConfig


def policy_from_config(config: RiskConfig) -> RiskPolicy:
    return RiskPolicy(
        allowed_symbols=tuple(config.allowed_symbols),
        max_notional_per_trade=Decimal(config.max_notional_per_trade),
        max_orders_per_day=config.max_orders_per_day,
        manual_approval_required=config.manual_approval_required,
    )


def run_risk_checks(
    event_id: str,
    risk_config: RiskConfig,
    store: EventStore,
    audit: AuditLog,
    engine: RiskEngine | None = None,
) -> tuple[RiskCheck, StagedOrder | None]:
    event = store.get_event(event_id)
    decision = store.get_latest_decision_for_event(event_id)
    risk_engine = engine or RiskEngine()
    risk_check = risk_engine.evaluate(event, decision, policy_from_config(risk_config), store)
    store.save_risk_check(risk_check)
    order = risk_engine.build_staged_order(risk_check)
    if order is not None:
        store.save_staged_order(order)
        audit.record(
            "order.staged",
            "order staged after risk approval",
            subject_type="order",
            subject_id=order.order_id,
            metadata={"event_id": event_id, "risk_check_id": risk_check.risk_check_id},
        )
    audit.record(
        "risk_check.completed",
        f"risk check {risk_check.status.value}",
        subject_type="risk_check",
        subject_id=risk_check.risk_check_id,
        metadata={"event_id": event_id},
    )
    return risk_check, order

