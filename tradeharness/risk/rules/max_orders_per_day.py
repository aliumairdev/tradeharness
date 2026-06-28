from tradeharness.domain.enums import RuleStatus
from tradeharness.domain.models import DecisionResult, MarketEvent, RuleResult
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.rules.base import RiskRule


class MaxOrdersPerDayRule(RiskRule):
    rule_id = "max_orders_per_day"

    def evaluate(
        self, event: MarketEvent, decision: DecisionResult, policy: RiskPolicy, store: EventStore
    ) -> RuleResult:
        count = store.count_orders_for_day(event.received_at.date().isoformat())
        passed = count < policy.max_orders_per_day
        return RuleResult(
            self.rule_id,
            RuleStatus.PASSED if passed else RuleStatus.FAILED,
            not passed,
            "daily order count is within limit" if passed else "daily order count limit reached",
            {"current_count": count, "limit": policy.max_orders_per_day},
        )

