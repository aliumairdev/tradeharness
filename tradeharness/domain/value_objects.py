from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Symbol:
    value: str

    def __post_init__(self) -> None:
        normalized = self.value.strip().upper()
        if not normalized:
            raise ValueError("symbol cannot be blank")
        object.__setattr__(self, "value", normalized)


@dataclass(frozen=True)
class Money:
    value: Decimal

    def __post_init__(self) -> None:
        if self.value < 0:
            raise ValueError("money cannot be negative")


@dataclass(frozen=True)
class Quantity:
    value: Decimal

    def __post_init__(self) -> None:
        if self.value <= 0:
            raise ValueError("quantity must be positive")

