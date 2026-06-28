from datetime import datetime
from decimal import Decimal

from pydantic import Field

from tradeharness.domain.enums import ExecutionStatus, OrderSide, OrderStatus, OrderType
from tradeharness.schemas.base import StrictModel


class StagedOrderSchema(StrictModel):
    order_id: str
    event_id: str
    decision_id: str
    risk_check_id: str
    symbol: str
    side: OrderSide
    quantity: Decimal = Field(gt=0)
    order_type: OrderType
    limit_price: Decimal | None = Field(default=None, gt=0)
    stop_loss: Decimal | None = Field(default=None, gt=0)
    take_profit: Decimal | None = Field(default=None, gt=0)
    status: OrderStatus
    created_at: datetime
    approved_at: datetime | None = None
    rejected_at: datetime | None = None
    status_reason: str | None = None


class ExecutionResultSchema(StrictModel):
    execution_id: str
    order_id: str
    executor_id: str
    status: ExecutionStatus
    instructions: str
    simulated_fill_price: Decimal | None = None
    executed_at: datetime

