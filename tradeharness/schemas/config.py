from decimal import Decimal

from pydantic import Field, field_validator

from tradeharness.schemas.base import StrictModel


class StorageConfig(StrictModel):
    database_path: str = "data/tradeharness.sqlite3"
    audit_log_path: str = "data/audit.jsonl"


class RiskConfig(StrictModel):
    allowed_symbols: list[str] = ["AAPL", "SPY", "BTCUSD"]
    max_notional_per_trade: Decimal = Field(default=Decimal("10000"), gt=0)
    max_orders_per_day: int = Field(default=5, gt=0)
    manual_approval_required: bool = True

    @field_validator("max_notional_per_trade", mode="before")
    @classmethod
    def parse_decimal(cls, value: object) -> Decimal:
        return Decimal(str(value))


class ProviderConfig(StrictModel):
    codex_enabled: bool = False
    claude_enabled: bool = False


class ExecutionConfig(StrictModel):
    live_trading_enabled: bool = False


class AppConfig(StrictModel):
    storage: StorageConfig = StorageConfig()
    risk: RiskConfig = RiskConfig()
    providers: ProviderConfig = ProviderConfig()
    execution: ExecutionConfig = ExecutionConfig()
