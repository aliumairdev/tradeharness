from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class BuiltinSkill:
    skill_id: str
    instructions: str
    allowed_tools: list[str]
    forbidden_tools: list[str]
    output_schema: dict[str, Any]

    def run(self, context: dict[str, Any]) -> dict[str, Any]:
        return {
            "skill_id": self.skill_id,
            "status": "completed",
            "summary": f"Skill {self.skill_id} completed with local deterministic runner.",
            "context": context,
        }

