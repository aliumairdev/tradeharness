from tradeharness.domain.enums import DecisionAction, RuleStatus
from tradeharness.domain.models import DecisionResult, MarketEvent, RuleResult
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.rules.base import RiskRule


class MaxNotionalRule(RiskRule):
    rule_id = "max_notional"

    def evaluate(
        self, event: MarketEvent, decision: DecisionResult, policy: RiskPolicy, store: EventStore
    ) -> RuleResult:
        if decision.action != DecisionAction.TRADE or decision.quantity is None:
            return RuleResult(self.rule_id, RuleStatus.SKIPPED, False, "no trade decision")
        notional = decision.quantity * event.price
        passed = notional <= policy.max_notional_per_trade
        return RuleResult(
            self.rule_id,
            RuleStatus.PASSED if passed else RuleStatus.FAILED,
            not passed,
            "notional is within limit" if passed else "notional exceeds max_notional_per_trade",
            {"notional": str(notional), "limit": str(policy.max_notional_per_trade)},
        )

