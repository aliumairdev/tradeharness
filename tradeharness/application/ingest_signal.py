from pathlib import Path

from tradeharness.ports.audit_log import AuditLog
from tradeharness.ports.event_store import EventStore
from tradeharness.ports.signal_source import SignalSource


def ingest_signal_file(path: Path, source: SignalSource, store: EventStore, audit: AuditLog):
    event = source.parse_signal(path)
    saved = store.save_market_event(event)
    audit.record(
        "market_event.ingested",
        "market event ingested",
        subject_type="market_event",
        subject_id=saved.event_id,
        metadata={"symbol": saved.symbol, "source_type": saved.source_type},
    )
    return saved

