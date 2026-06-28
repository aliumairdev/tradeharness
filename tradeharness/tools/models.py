from dataclasses import dataclass
from typing import Any, Callable

from tradeharness.domain.enums import ToolPermissionLevel


@dataclass(frozen=True)
class BuiltinTool:
    tool_id: str
    name: str
    description: str
    permission_level: ToolPermissionLevel
    side_effects: list[str]
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    handler: Callable[[dict[str, Any]], dict[str, Any]]

    def run(self, input: dict[str, Any]) -> dict[str, Any]:
        return self.handler(input)

