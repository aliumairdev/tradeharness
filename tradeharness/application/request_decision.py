from tradeharness.application.build_context import build_decision_context
from tradeharness.domain.models import DecisionResult
from tradeharness.ports.audit_log import AuditLog
from tradeharness.ports.decision_provider import DecisionProvider
from tradeharness.ports.event_store import EventStore
from tradeharness.schemas.decision import DecisionResultSchema


def _validate_decision(decision: DecisionResult) -> None:
    DecisionResultSchema.model_validate(
        {
            "decision_id": decision.decision_id,
            "event_id": decision.event_id,
            "provider_id": decision.provider_id,
            "action": decision.action,
            "side": decision.side,
            "symbol": decision.symbol,
            "quantity": decision.quantity,
            "order_type": decision.order_type,
            "limit_price": decision.limit_price,
            "stop_loss": decision.stop_loss,
            "take_profit": decision.take_profit,
            "confidence": decision.confidence,
            "rationale": decision.rationale,
            "created_at": decision.created_at,
        }
    )


def request_decision(event_id: str, provider: DecisionProvider, store: EventStore, audit: AuditLog) -> DecisionResult:
    event = store.get_event(event_id)
    context = build_decision_context(event)
    decision = provider.decide(context)
    _validate_decision(decision)
    saved = store.save_decision(decision)
    audit.record(
        "decision.created",
        "decision provider returned a validated proposal",
        actor_type="provider",
        actor_id=provider.provider_id,
        subject_type="decision",
        subject_id=saved.decision_id,
        metadata={"event_id": event_id, "action": saved.action.value},
    )
    return saved

