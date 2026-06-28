import os
from pathlib import Path
from typing import Any

import yaml

from tradeharness.schemas.config import AppConfig


def load_config(path: str | Path | None = None) -> AppConfig:
    config_path = Path(path or os.environ.get("TRADEHARNESS_CONFIG", "tradeharness.yml"))
    if not config_path.exists():
        return AppConfig()
    with config_path.open("r", encoding="utf-8") as handle:
        data: dict[str, Any] = yaml.safe_load(handle) or {}
    return AppConfig.model_validate(data)


def write_default_config(path: str | Path = "tradeharness.yml") -> Path:
    target = Path(path)
    if target.exists():
        return target
    target.write_text(
        """storage:
  database_path: data/tradeharness.sqlite3
  audit_log_path: data/audit.jsonl
risk:
  allowed_symbols:
    - AAPL
    - SPY
    - BTCUSD
  max_notional_per_trade: 10000
  max_orders_per_day: 5
  manual_approval_required: true
providers:
  codex_enabled: false
  claude_enabled: false
execution:
  live_trading_enabled: false
""",
        encoding="utf-8",
    )
    return target

