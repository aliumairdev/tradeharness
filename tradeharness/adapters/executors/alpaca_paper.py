from tradeharness.domain.errors import ProviderUnavailableError


class AlpacaPaperExecutor:
    executor_id = "alpaca-paper"

    def execute(self, approved_order: object) -> object:
        raise ProviderUnavailableError("Alpaca paper execution is future work and disabled in v0.1")

