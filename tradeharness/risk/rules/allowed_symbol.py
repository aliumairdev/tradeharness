from tradeharness.domain.enums import RuleStatus
from tradeharness.domain.models import DecisionResult, MarketEvent, RuleResult
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore
from tradeharness.risk.rules.base import RiskRule


class AllowedSymbolRule(RiskRule):
    rule_id = "allowed_symbol"

    def evaluate(
        self, event: MarketEvent, decision: DecisionResult, policy: RiskPolicy, store: EventStore
    ) -> RuleResult:
        allowed = decision.symbol.upper() in policy.normalized_symbols()
        return RuleResult(
            rule_id=self.rule_id,
            status=RuleStatus.PASSED if allowed else RuleStatus.FAILED,
            blocking=not allowed,
            message="symbol is allowed" if allowed else f"symbol {decision.symbol} is not allowed",
        )

