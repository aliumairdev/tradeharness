from pathlib import Path
from typing import Protocol

from tradeharness.domain.models import MarketEvent


class SignalSource(Protocol):
    @property
    def source_id(self) -> str: ...

    def parse_signal(self, input_path: Path) -> MarketEvent: ...

