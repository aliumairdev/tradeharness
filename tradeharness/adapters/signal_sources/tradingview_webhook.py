from tradeharness.domain.errors import ProviderUnavailableError


class TradingViewWebhookSignalSource:
    source_id = "tradingview-webhook"

    def parse_signal(self, input_payload: object) -> object:
        raise ProviderUnavailableError("TradingView webhook ingestion is documented but not implemented in v0.1")

