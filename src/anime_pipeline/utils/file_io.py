import json
from pathlib import Path


def ensure_dir(path: str | Path) -> Path:
    """Create *path* and all parents if they do not exist, then return it as a Path."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def save_json(data: dict, path: str | Path) -> None:
    """Serialize *data* as indented JSON and write it to *path*."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
