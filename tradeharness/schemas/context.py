from decimal import Decimal
from typing import Any

from tradeharness.schemas.base import StrictModel


class DecisionContext(StrictModel):
    event_id: str
    symbol: str
    timeframe: str
    side: str
    price: Decimal
    market_context: dict[str, Any] = {}

