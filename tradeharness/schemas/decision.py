from datetime import datetime
from decimal import Decimal

from pydantic import Field, model_validator

from tradeharness.domain.enums import DecisionAction, OrderSide, OrderType
from tradeharness.schemas.base import StrictModel


class DecisionResultSchema(StrictModel):
    decision_id: str
    event_id: str
    provider_id: str
    action: DecisionAction
    side: OrderSide | None = None
    symbol: str
    quantity: Decimal | None = Field(default=None, gt=0)
    order_type: OrderType | None = None
    limit_price: Decimal | None = Field(default=None, gt=0)
    stop_loss: Decimal | None = Field(default=None, gt=0)
    take_profit: Decimal | None = Field(default=None, gt=0)
    confidence: Decimal = Field(ge=0, le=1)
    rationale: str
    created_at: datetime

    @model_validator(mode="after")
    def trade_fields_required(self) -> "DecisionResultSchema":
        if self.action == DecisionAction.TRADE:
            missing = [
                field
                for field in ("side", "quantity", "order_type")
                if getattr(self, field) is None
            ]
            if missing:
                raise ValueError(f"trade decision missing fields: {', '.join(missing)}")
        return self

