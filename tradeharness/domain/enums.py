from enum import StrEnum


class SignalSide(StrEnum):
    BUY = "buy"
    SELL = "sell"


class DecisionAction(StrEnum):
    TRADE = "trade"
    NO_TRADE = "no_trade"


class OrderSide(StrEnum):
    BUY = "buy"
    SELL = "sell"


class OrderType(StrEnum):
    MARKET = "market"
    LIMIT = "limit"


class RiskStatus(StrEnum):
    APPROVED = "approved"
    REJECTED = "rejected"


class RuleStatus(StrEnum):
    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"


class OrderStatus(StrEnum):
    STAGED = "staged"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXECUTION_REQUESTED = "execution_requested"
    EXECUTED = "executed"
    FAILED = "failed"


class ExecutionStatus(StrEnum):
    INSTRUCTIONS_GENERATED = "instructions_generated"
    SIMULATED_FILLED = "simulated_filled"
    FAILED = "failed"


class ToolPermissionLevel(StrEnum):
    READ = "read"
    COMPUTE = "compute"
    STAGE = "stage"
    EXECUTE = "execute"
    ADMIN = "admin"

