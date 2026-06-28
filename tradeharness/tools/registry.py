from tradeharness.domain.enums import ToolPermissionLevel
from tradeharness.infrastructure.security import ai_can_access_tool
from tradeharness.tools.models import BuiltinTool


class ToolRegistry:
    def __init__(self, tools: list[BuiltinTool] | None = None) -> None:
        self._tools = {tool.tool_id: tool for tool in tools or default_tools()}

    def list(self) -> list[BuiltinTool]:
        return list(self._tools.values())

    def ai_visible_tools(self) -> list[BuiltinTool]:
        return [tool for tool in self._tools.values() if ai_can_access_tool(tool.permission_level)]

    def get(self, tool_id: str) -> BuiltinTool:
        return self._tools[tool_id]


def default_tools() -> list[BuiltinTool]:
    from tradeharness.tools.builtin.risk.calculate_position_size import tool as position_size
    from tradeharness.tools.builtin.risk.check_policy_limits import tool as policy_limits
    from tradeharness.tools.builtin.orders.stage_order import tool as stage_order
    from tradeharness.tools.builtin.journal.create_trade_note import tool as trade_note

    return [position_size, policy_limits, stage_order, trade_note]


def permission_values() -> list[str]:
    return [level.value for level in ToolPermissionLevel]

