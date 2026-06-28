from decimal import Decimal

from tradeharness.domain.enums import ToolPermissionLevel
from tradeharness.tools.models import BuiltinTool


def calculate(input: dict) -> dict:
    risk_amount = Decimal(str(input["risk_amount"]))
    per_unit_risk = Decimal(str(input["per_unit_risk"]))
    quantity = risk_amount / per_unit_risk
    return {"quantity": str(quantity)}


tool = BuiltinTool(
    tool_id="risk.calculate_position_size",
    name="Calculate position size",
    description="Calculate quantity from risk amount and per-unit risk.",
    permission_level=ToolPermissionLevel.COMPUTE,
    side_effects=[],
    input_schema={"type": "object", "required": ["risk_amount", "per_unit_risk"]},
    output_schema={"type": "object", "required": ["quantity"]},
    handler=calculate,
)

