from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from typing import Any

from tradeharness.domain.enums import (
    DecisionAction,
    ExecutionStatus,
    OrderSide,
    OrderStatus,
    OrderType,
    RiskStatus,
    RuleStatus,
    SignalSide,
)


@dataclass(frozen=True)
class MarketEvent:
    event_id: str
    source_id: str
    source_type: str
    symbol: str
    timeframe: str
    signal_type: str
    side: SignalSide
    observed_at: datetime
    received_at: datetime
    price: Decimal
    payload_hash: str
    raw_payload: dict[str, Any]


@dataclass(frozen=True)
class DecisionResult:
    decision_id: str
    event_id: str
    provider_id: str
    action: DecisionAction
    side: OrderSide | None
    symbol: str
    quantity: Decimal | None
    order_type: OrderType | None
    limit_price: Decimal | None
    stop_loss: Decimal | None
    take_profit: Decimal | None
    confidence: Decimal
    rationale: str
    created_at: datetime


@dataclass(frozen=True)
class RuleResult:
    rule_id: str
    status: RuleStatus
    blocking: bool
    message: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RiskCheck:
    risk_check_id: str
    event_id: str
    decision_id: str
    status: RiskStatus
    rule_results: list[RuleResult]
    approved_order_candidate: dict[str, Any] | None
    created_at: datetime


@dataclass(frozen=True)
class StagedOrder:
    order_id: str
    event_id: str
    decision_id: str
    risk_check_id: str
    symbol: str
    side: OrderSide
    quantity: Decimal
    order_type: OrderType
    limit_price: Decimal | None
    stop_loss: Decimal | None
    take_profit: Decimal | None
    status: OrderStatus
    created_at: datetime
    approved_at: datetime | None = None
    rejected_at: datetime | None = None
    status_reason: str | None = None


@dataclass(frozen=True)
class ExecutionResult:
    execution_id: str
    order_id: str
    executor_id: str
    status: ExecutionStatus
    instructions: str
    simulated_fill_price: Decimal | None
    executed_at: datetime

