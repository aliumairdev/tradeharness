from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class RiskPolicy:
    allowed_symbols: tuple[str, ...]
    max_notional_per_trade: Decimal
    max_orders_per_day: int
    manual_approval_required: bool = True

    def normalized_symbols(self) -> set[str]:
        return {symbol.upper() for symbol in self.allowed_symbols}

