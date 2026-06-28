from tradeharness.domain.errors import ProviderUnavailableError


class AnthropicApiDecisionProvider:
    provider_id = "anthropic-api"

    def decide(self, context: object) -> object:
        raise ProviderUnavailableError("Anthropic API provider is future work")

