from typing import Any

from tradeharness.domain.enums import ToolPermissionLevel
from tradeharness.schemas.base import StrictModel


class ToolMetadata(StrictModel):
    tool_id: str
    name: str
    description: str
    permission_level: ToolPermissionLevel
    side_effects: list[str]
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]

