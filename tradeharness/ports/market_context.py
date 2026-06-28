from typing import Any, Protocol


class MarketContextProvider(Protocol):
    @property
    def provider_id(self) -> str: ...

    def get_context(self, symbol: str, timeframe: str) -> dict[str, Any]: ...

