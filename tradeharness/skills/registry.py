from tradeharness.skills.models import BuiltinSkill


class SkillRegistry:
    def __init__(self, skills: list[BuiltinSkill] | None = None) -> None:
        self._skills = {skill.skill_id: skill for skill in skills or default_skills()}

    def list(self) -> list[BuiltinSkill]:
        return list(self._skills.values())

    def get(self, skill_id: str) -> BuiltinSkill:
        return self._skills[skill_id]


def default_skills() -> list[BuiltinSkill]:
    output_schema = {"type": "object", "required": ["skill_id", "status", "summary"]}
    return [
        BuiltinSkill(
            skill_id="pre_trade_analysis",
            instructions="Analyze market event context using read and compute tools only.",
            allowed_tools=["risk.calculate_position_size", "risk.check_policy_limits"],
            forbidden_tools=["orders.stage_order", "journal.create_trade_note"],
            output_schema=output_schema,
        ),
        BuiltinSkill(
            skill_id="risk_review",
            instructions="Review deterministic risk outcomes without changing orders.",
            allowed_tools=["risk.check_policy_limits"],
            forbidden_tools=["orders.stage_order", "journal.create_trade_note"],
            output_schema=output_schema,
        ),
        BuiltinSkill(
            skill_id="post_trade_journal",
            instructions="Create post-trade journal context after application approval.",
            allowed_tools=[],
            forbidden_tools=["orders.stage_order"],
            output_schema=output_schema,
        ),
        BuiltinSkill(
            skill_id="daily_market_brief",
            instructions="Produce a read-only local market brief.",
            allowed_tools=[],
            forbidden_tools=["orders.stage_order", "journal.create_trade_note"],
            output_schema=output_schema,
        ),
    ]

