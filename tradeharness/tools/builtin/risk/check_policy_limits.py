from decimal import Decimal

from tradeharness.domain.enums import ToolPermissionLevel
from tradeharness.tools.models import BuiltinTool


def check(input: dict) -> dict:
    notional = Decimal(str(input["quantity"])) * Decimal(str(input["price"]))
    limit = Decimal(str(input["max_notional"]))
    return {"notional": str(notional), "within_limit": notional <= limit}


tool = BuiltinTool(
    tool_id="risk.check_policy_limits",
    name="Check policy limits",
    description="Check simple notional limit locally.",
    permission_level=ToolPermissionLevel.COMPUTE,
    side_effects=[],
    input_schema={"type": "object", "required": ["quantity", "price", "max_notional"]},
    output_schema={"type": "object", "required": ["notional", "within_limit"]},
    handler=check,
)

