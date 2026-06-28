from tradeharness.domain.enums import ExecutionStatus, OrderStatus
from tradeharness.domain.errors import SafetyError
from tradeharness.domain.models import ExecutionResult, StagedOrder
from tradeharness.utils.ids import new_id
from tradeharness.utils.time import utc_now


class ManualTradingViewExecutor:
    executor_id = "manual-tradingview"

    def execute(self, approved_order: StagedOrder) -> ExecutionResult:
        if approved_order.status != OrderStatus.APPROVED:
            raise SafetyError("manual TradingView executor requires an approved staged order")
        price_line = (
            f"Limit price: {approved_order.limit_price}"
            if approved_order.limit_price is not None
            else "Market order: use current paper price"
        )
        instructions = "\n".join(
            [
                "Manual TradingView paper execution instructions.",
                "Do not use a live brokerage account.",
                f"Symbol: {approved_order.symbol}",
                f"Side: {approved_order.side.value}",
                f"Quantity: {approved_order.quantity}",
                f"Order type: {approved_order.order_type.value}",
                price_line,
                f"Stop loss: {approved_order.stop_loss or 'none'}",
                f"Take profit: {approved_order.take_profit or 'none'}",
            ]
        )
        return ExecutionResult(
            execution_id=new_id("exe"),
            order_id=approved_order.order_id,
            executor_id=self.executor_id,
            status=ExecutionStatus.INSTRUCTIONS_GENERATED,
            instructions=instructions,
            simulated_fill_price=None,
            executed_at=utc_now(),
        )

