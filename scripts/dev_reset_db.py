from pathlib import Path


for path in [Path("data/tradeharness.sqlite3"), Path("data/audit.jsonl")]:
    if path.exists():
        path.unlink()
        print(f"removed {path}")

