from tradeharness.domain.enums import ToolPermissionLevel
from tradeharness.tools.models import BuiltinTool


def stage(input: dict) -> dict:
    return {"status": "requires_application_approval", "input": input}


tool = BuiltinTool(
    tool_id="orders.stage_order",
    name="Stage order",
    description="Application-only stage-order placeholder.",
    permission_level=ToolPermissionLevel.STAGE,
    side_effects=["local_order_stage_request"],
    input_schema={"type": "object"},
    output_schema={"type": "object", "required": ["status"]},
    handler=stage,
)

