from tradeharness.skills.registry import SkillRegistry


def run_skill(skill_id: str, context: dict, registry: SkillRegistry | None = None) -> dict:
    return (registry or SkillRegistry()).get(skill_id).run(context)

