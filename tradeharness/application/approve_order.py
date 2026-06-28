from tradeharness.domain.enums import OrderStatus
from tradeharness.ports.audit_log import AuditLog
from tradeharness.ports.event_store import EventStore


def approve_order(order_id: str, store: EventStore, audit: AuditLog):
    order = store.update_order_status(order_id, OrderStatus.APPROVED, "approved manually")
    audit.record("order.approved", "order approved manually", subject_type="order", subject_id=order_id)
    return order


def reject_order(order_id: str, store: EventStore, audit: AuditLog, reason: str = "rejected manually"):
    order = store.update_order_status(order_id, OrderStatus.REJECTED, reason)
    audit.record("order.rejected", "order rejected manually", subject_type="order", subject_id=order_id)
    return order

