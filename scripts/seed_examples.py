from pathlib import Path

from tradeharness.adapters.audit.jsonl import JsonlAuditLog
from tradeharness.adapters.signal_sources.json_file import JsonFileSignalSource
from tradeharness.adapters.stores.sqlite import SQLiteEventStore
from tradeharness.application.ingest_signal import ingest_signal_file


store = SQLiteEventStore("data/tradeharness.sqlite3")
audit = JsonlAuditLog("data/audit.jsonl")
source = JsonFileSignalSource()
store.initialize()

for signal in Path("examples/signals").glob("*.json"):
    event = ingest_signal_file(signal, source, store, audit)
    print(event.event_id)

