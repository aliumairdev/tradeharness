from tradeharness.ports.audit_log import AuditLog
from tradeharness.ports.event_store import EventStore


def set_kill_switch(enabled: bool, store: EventStore, audit: AuditLog) -> bool:
    store.set_setting("kill_switch_enabled", enabled)
    audit.record(
        "kill_switch.changed",
        "kill switch enabled" if enabled else "kill switch disabled",
        subject_type="kill_switch",
        subject_id="global",
        metadata={"enabled": enabled},
    )
    return enabled


def get_kill_switch(store: EventStore) -> bool:
    return bool(store.get_setting("kill_switch_enabled", False))

