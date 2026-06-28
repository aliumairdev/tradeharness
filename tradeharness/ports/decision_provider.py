from typing import Protocol

from tradeharness.domain.models import DecisionResult
from tradeharness.schemas.context import DecisionContext


class DecisionProvider(Protocol):
    @property
    def provider_id(self) -> str: ...

    def decide(self, context: DecisionContext) -> DecisionResult: ...

