from typing import Any, Protocol


class AuditLog(Protocol):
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
    ) -> None: ...

