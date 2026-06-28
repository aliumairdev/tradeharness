from tradeharness.domain.enums import ExecutionStatus, OrderStatus
from tradeharness.domain.errors import SafetyError
from tradeharness.domain.models import ExecutionResult, StagedOrder
from tradeharness.utils.ids import new_id
from tradeharness.utils.time import utc_now


class SimulatedExecutor:
    executor_id = "simulated"

    def execute(self, approved_order: StagedOrder) -> ExecutionResult:
        if approved_order.status != OrderStatus.APPROVED:
            raise SafetyError("simulated executor requires an approved staged order")
        fill_price = approved_order.limit_price
        return ExecutionResult(
            execution_id=new_id("exe"),
            order_id=approved_order.order_id,
            executor_id=self.executor_id,
            status=ExecutionStatus.SIMULATED_FILLED,
            instructions=f"Simulated fill for {approved_order.side.value} {approved_order.quantity} {approved_order.symbol}.",
            simulated_fill_price=fill_price,
            executed_at=utc_now(),
        )

