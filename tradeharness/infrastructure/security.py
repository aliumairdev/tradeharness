from tradeharness.domain.enums import ToolPermissionLevel


AI_ALLOWED_TOOL_LEVELS = {ToolPermissionLevel.READ, ToolPermissionLevel.COMPUTE}


def ai_can_access_tool(level: ToolPermissionLevel) -> bool:
    return level in AI_ALLOWED_TOOL_LEVELS

