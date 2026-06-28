from tradeharness.domain.enums import RuleStatus
from tradeharness.domain.models import DecisionResult, MarketEvent, RuleResult
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.rules.base import RiskRule


class ManualApprovalRule(RiskRule):
    rule_id = "manual_approval"

    def evaluate(
        self, event: MarketEvent, decision: DecisionResult, policy: RiskPolicy, store: EventStore
    ) -> RuleResult:
        return RuleResult(
            self.rule_id,
            RuleStatus.PASSED,
            False,
            "manual approval is required before execution"
            if policy.manual_approval_required
            else "manual approval disabled by config",
            {"required": policy.manual_approval_required},
        )

