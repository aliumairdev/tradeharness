from tradeharness.domain.errors import SafetyError
from tradeharness.domain.enums import OrderStatus
from tradeharness.ports.audit_log import AuditLog
from tradeharness.ports.event_store import EventStore
from tradeharness.ports.executor import Executor


def execute_order(order_id: str, executor: Executor, store: EventStore, audit: AuditLog):
    if bool(store.get_setting("kill_switch_enabled", False)):
        raise SafetyError("kill switch blocks execution")
    order = store.get_staged_order(order_id)
    if order.status != OrderStatus.APPROVED:
        raise SafetyError("order must be approved before execution")
    result = executor.execute(order)
    store.save_execution(result)
    audit.record(
        "order.executed",
        "executor completed local execution step",
        actor_type="executor",
        actor_id=executor.executor_id,
        subject_type="order",
        subject_id=order_id,
        metadata={"execution_id": result.execution_id, "status": result.status.value},
    )
    return result

