import json
from pathlib import Path
from typing import Any

from tradeharness.ports.audit_log import AuditLog
from tradeharness.utils.ids import new_id
from tradeharness.utils.time import utc_now
from tradeharness.utils.json import to_jsonable


class JsonlAuditLog(AuditLog):
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def record(
        self,
        event_type: str,
        message: str,
        *,
        actor_type: str = "system",
        actor_id: str = "tradeharness",
        subject_type: str | None = None,
        subject_id: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        payload = {
            "audit_id": new_id("aud"),
            "event_type": event_type,
            "actor_type": actor_type,
            "actor_id": actor_id,
            "subject_type": subject_type,
            "subject_id": subject_id,
            "message": message,
            "metadata": metadata or {},
            "created_at": utc_now(),
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(to_jsonable(payload), sort_keys=True) + "\n")

