from tradeharness.domain.enums import RuleStatus
from tradeharness.domain.models import DecisionResult, MarketEvent, RuleResult
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.rules.base import RiskRule


class KillSwitchRule(RiskRule):
    rule_id = "kill_switch"

    def evaluate(
        self, event: MarketEvent, decision: DecisionResult, policy: RiskPolicy, store: EventStore
    ) -> RuleResult:
        enabled = bool(store.get_setting("kill_switch_enabled", False))
        return RuleResult(
            self.rule_id,
            RuleStatus.FAILED if enabled else RuleStatus.PASSED,
            enabled,
            "kill switch is enabled" if enabled else "kill switch is off",
        )

