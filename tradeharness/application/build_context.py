from tradeharness.domain.models import MarketEvent
from tradeharness.schemas.context import DecisionContext


def build_decision_context(event: MarketEvent) -> DecisionContext:
    return DecisionContext(
        event_id=event.event_id,
        symbol=event.symbol,
        timeframe=event.timeframe,
        side=event.side.value,
        price=event.price,
        market_context={},
    )

