from tradeharness.domain.enums import RuleStatus
from tradeharness.domain.models import DecisionResult, MarketEvent, RuleResult
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.rules.base import RiskRule


class DuplicateSignalRule(RiskRule):
    rule_id = "duplicate_signal"

    def evaluate(
        self, event: MarketEvent, decision: DecisionResult, policy: RiskPolicy, store: EventStore
    ) -> RuleResult:
        duplicate = store.already_processed(event.event_id)
        return RuleResult(
            self.rule_id,
            RuleStatus.FAILED if duplicate else RuleStatus.PASSED,
            duplicate,
            "signal already has an order" if duplicate else "signal has not produced an order",
        )

