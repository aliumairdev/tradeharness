from tradeharness.domain.enums import DecisionAction, OrderStatus, RiskStatus, RuleStatus
from tradeharness.domain.models import DecisionResult, MarketEvent, RiskCheck, StagedOrder
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.rules import (
    AllowedSymbolRule,
    DuplicateSignalRule,
    KillSwitchRule,
    ManualApprovalRule,
    MaxNotionalRule,
    MaxOrdersPerDayRule,
)
from tradeharness.utils.ids import new_id
from tradeharness.utils.time import utc_now


class RiskEngine:
    def __init__(self, rules: list[object] | None = None) -> None:
        self.rules = rules or [
            KillSwitchRule(),
            DuplicateSignalRule(),
            AllowedSymbolRule(),
            MaxNotionalRule(),
            MaxOrdersPerDayRule(),
            ManualApprovalRule(),
        ]

    def evaluate(
        self,
        event: MarketEvent,
        decision: DecisionResult,
        policy: RiskPolicy,
        store: EventStore,
    ) -> RiskCheck:
        results = [rule.evaluate(event, decision, policy, store) for rule in self.rules]
        failed = any(result.status == RuleStatus.FAILED and result.blocking for result in results)
        approved = decision.action == DecisionAction.TRADE and not failed
        candidate = None
        if approved and decision.side and decision.quantity and decision.order_type:
            candidate = {
                "order_id": new_id("ord"),
                "event_id": event.event_id,
                "decision_id": decision.decision_id,
                "symbol": decision.symbol,
                "side": decision.side.value,
                "quantity": str(decision.quantity),
                "order_type": decision.order_type.value,
                "limit_price": str(decision.limit_price) if decision.limit_price else None,
                "stop_loss": str(decision.stop_loss) if decision.stop_loss else None,
                "take_profit": str(decision.take_profit) if decision.take_profit else None,
            }
        return RiskCheck(
            risk_check_id=new_id("risk"),
            event_id=event.event_id,
            decision_id=decision.decision_id,
            status=RiskStatus.APPROVED if approved else RiskStatus.REJECTED,
            rule_results=results,
            approved_order_candidate=candidate,
            created_at=utc_now(),
        )

    def build_staged_order(self, risk_check: RiskCheck) -> StagedOrder | None:
        if risk_check.status != RiskStatus.APPROVED or risk_check.approved_order_candidate is None:
            return None
        candidate = risk_check.approved_order_candidate
        from decimal import Decimal
        from tradeharness.domain.enums import OrderSide, OrderType

        return StagedOrder(
            order_id=str(candidate["order_id"]),
            event_id=str(candidate["event_id"]),
            decision_id=str(candidate["decision_id"]),
            risk_check_id=risk_check.risk_check_id,
            symbol=str(candidate["symbol"]),
            side=OrderSide(str(candidate["side"])),
            quantity=Decimal(str(candidate["quantity"])),
            order_type=OrderType(str(candidate["order_type"])),
            limit_price=Decimal(str(candidate["limit_price"])) if candidate.get("limit_price") else None,
            stop_loss=Decimal(str(candidate["stop_loss"])) if candidate.get("stop_loss") else None,
            take_profit=Decimal(str(candidate["take_profit"])) if candidate.get("take_profit") else None,
            status=OrderStatus.STAGED,
            created_at=utc_now(),
        )

