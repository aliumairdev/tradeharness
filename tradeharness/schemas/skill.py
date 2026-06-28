from typing import Any

from tradeharness.schemas.base import StrictModel


class SkillMetadata(StrictModel):
    skill_id: str
    instructions: str
    allowed_tools: list[str]
    forbidden_tools: list[str]
    output_schema: dict[str, Any]

