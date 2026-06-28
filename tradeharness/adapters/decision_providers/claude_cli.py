from tradeharness.domain.errors import ProviderUnavailableError
from tradeharness.schemas.context import DecisionContext


class ClaudeCliDecisionProvider:
    provider_id = "claude"

    def __init__(self, enabled: bool = False) -> None:
        self.enabled = enabled

    def decide(self, context: DecisionContext) -> object:
        if not self.enabled:
            raise ProviderUnavailableError("Claude Code provider is disabled by default in v0.1")
        raise ProviderUnavailableError("Claude Code provider is a guarded v0.1 stub")

