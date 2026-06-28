from pathlib import Path
from tempfile import TemporaryDirectory

from tradeharness.adapters.stores.sqlite import SQLiteEventStore


class MemoryEventStore(SQLiteEventStore):
    """Temporary SQLite-backed store useful for tests."""

    def __init__(self) -> None:
        self._directory = TemporaryDirectory()
        super().__init__(Path(self._directory.name) / "memory.sqlite3")

