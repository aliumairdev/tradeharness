from tradeharness.domain.errors import ProviderUnavailableError


class OpenAIApiDecisionProvider:
    provider_id = "openai-api"

    def decide(self, context: object) -> object:
        raise ProviderUnavailableError("OpenAI API provider is future work")

