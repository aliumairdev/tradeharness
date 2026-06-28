from tradeharness.domain.errors import ProviderUnavailableError


class TradingViewMcpMarketContextProvider:
    provider_id = "tradingview-mcp"

    def get_context(self, symbol: str, timeframe: str) -> dict[str, object]:
        raise ProviderUnavailableError("TradingView MCP is optional read-only future work")

