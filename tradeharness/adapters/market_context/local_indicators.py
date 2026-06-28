class LocalIndicatorsMarketContextProvider:
    provider_id = "local-indicators"

    def get_context(self, symbol: str, timeframe: str) -> dict[str, object]:
        return {"symbol": symbol, "timeframe": timeframe, "source": self.provider_id}

