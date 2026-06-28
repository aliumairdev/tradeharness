from tradeharness.ports.skill import Skill


def run_skill(skill: Skill, context: dict):
    return skill.run(context)

