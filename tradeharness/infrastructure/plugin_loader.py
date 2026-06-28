from importlib.metadata import entry_points
from typing import Any


def load_entry_point_group(group: str) -> list[Any]:
    discovered = entry_points()
    selected = discovered.select(group=group)
    return [entry_point.load() for entry_point in selected]

