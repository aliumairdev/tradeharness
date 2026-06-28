from abc import ABC, abstractmethod

from tradeharness.domain.models import DecisionResult, MarketEvent, RuleResult
from tradeharness.domain.policies import RiskPolicy
from tradeharness.ports.event_store import EventStore


class RiskRule(ABC):
    rule_id: str

    @abstractmethod
    def evaluate(
        self,
        event: MarketEvent,
        decision: DecisionResult,
        policy: RiskPolicy,
        store: EventStore,
    ) -> RuleResult: ...

