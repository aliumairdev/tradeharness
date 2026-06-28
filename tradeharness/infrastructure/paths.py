from pathlib import Path


def project_path(path: str | Path) -> Path:
    return Path(path).expanduser()


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

