from datetime import datetime
from typing import Any

from tradeharness.domain.enums import RiskStatus, RuleStatus
from tradeharness.schemas.base import StrictModel


class RuleResultSchema(StrictModel):
    rule_id: str
    status: RuleStatus
    blocking: bool
    message: str
    metadata: dict[str, Any] = {}


class RiskCheckSchema(StrictModel):
    risk_check_id: str
    event_id: str
    decision_id: str
    status: RiskStatus
    rule_results: list[RuleResultSchema]
    approved_order_candidate: dict[str, Any] | None
    created_at: datetime

