from tradeharness.domain.enums import ToolPermissionLevel
from tradeharness.tools.models import BuiltinTool


def create_note(input: dict) -> dict:
    return {"note": str(input.get("note", "")), "status": "created_locally"}


tool = BuiltinTool(
    tool_id="journal.create_trade_note",
    name="Create trade note",
    description="Create a local trade note.",
    permission_level=ToolPermissionLevel.STAGE,
    side_effects=["local_journal_write"],
    input_schema={"type": "object"},
    output_schema={"type": "object", "required": ["note", "status"]},
    handler=create_note,
)

