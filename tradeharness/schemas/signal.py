from datetime import datetime
from decimal import Decimal

from pydantic import Field, field_validator

from tradeharness.domain.enums import SignalSide
from tradeharness.schemas.base import StrictModel


class SignalInput(StrictModel):
    source_id: str = "json-file"
    source_type: str = "json_file"
    symbol: str
    timeframe: str
    signal_type: str
    side: SignalSide
    observed_at: datetime
    price: Decimal = Field(gt=0)

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        normalized = value.strip().upper()
        if not normalized:
            raise ValueError("symbol cannot be blank")
        return normalized

    @field_validator("price", mode="before")
    @classmethod
    def parse_price(cls, value: object) -> Decimal:
        return Decimal(str(value))

    @field_validator("side", mode="before")
    @classmethod
    def parse_side(cls, value: object) -> SignalSide:
        return value if isinstance(value, SignalSide) else SignalSide(str(value))

    @field_validator("observed_at", mode="before")
    @classmethod
    def parse_observed_at(cls, value: object) -> datetime:
        return value if isinstance(value, datetime) else datetime.fromisoformat(str(value))
