from dataclasses import dataclass
from decimal import Decimal

from tradeharness.domain.enums import DecisionAction, OrderSide, OrderType
from tradeharness.domain.models import DecisionResult
from tradeharness.schemas.context import DecisionContext
from tradeharness.utils.ids import new_id
from tradeharness.utils.time import utc_now


@dataclass
class ManualDecisionProvider:
    action: DecisionAction = DecisionAction.NO_TRADE
    side: OrderSide | None = None
    quantity: Decimal | None = None
    order_type: OrderType | None = None
    limit_price: Decimal | None = None
    stop_loss: Decimal | None = None
    take_profit: Decimal | None = None
    confidence: Decimal = Decimal("0.5")
    rationale: str = "Manual decision entered locally."

    @property
    def provider_id(self) -> str:
        return "manual"

    def decide(self, context: DecisionContext) -> DecisionResult:
        return DecisionResult(
            decision_id=new_id("dec"),
            event_id=context.event_id,
            provider_id=self.provider_id,
            action=self.action,
            side=self.side,
            symbol=context.symbol,
            quantity=self.quantity,
            order_type=self.order_type,
            limit_price=self.limit_price,
            stop_loss=self.stop_loss,
            take_profit=self.take_profit,
            confidence=self.confidence,
            rationale=self.rationale,
            created_at=utc_now(),
        )


class SimulatedDecisionProvider:
    provider_id = "simulated"

    def decide(self, context: DecisionContext) -> DecisionResult:
        return DecisionResult(
            decision_id=new_id("dec"),
            event_id=context.event_id,
            provider_id=self.provider_id,
            action=DecisionAction.TRADE,
            side=OrderSide(context.side),
            symbol=context.symbol,
            quantity=Decimal("1"),
            order_type=OrderType.MARKET,
            limit_price=None,
            stop_loss=None,
            take_profit=None,
            confidence=Decimal("0.75"),
            rationale="Deterministic simulated provider for local tests.",
            created_at=utc_now(),
        )

