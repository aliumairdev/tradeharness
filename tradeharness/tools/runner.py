from tradeharness.tools.registry import ToolRegistry


def run_tool(tool_id: str, input: dict, registry: ToolRegistry | None = None) -> dict:
    return (registry or ToolRegistry()).get(tool_id).run(input)

