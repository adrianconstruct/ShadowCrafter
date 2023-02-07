"""Simple file storage helpers for keeping log entries in JSON."""
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

STORAGE_DIR = Path("logs")
STORAGE_DIR.mkdir(parents=True, exist_ok=True)


def _write_entries(path: Path, entries: List[Dict[str, Any]]) -> None:
    path.write_text(json.dumps(entries, indent=2, ensure_ascii=False))


def _read_entries(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    return json.loads(path.read_text())


def append_entry(message: str, prompts: List[str], tags: List[str]) -> Path:
    """Add a new log entry for today."""
    now = datetime.utcnow()
    filename = now.strftime("%Y-%m-%d.json")
    path = STORAGE_DIR / filename
    entry = {
        "timestamp": now.isoformat(),
        "message": message,
        "prompts": prompts,
        "tags": tags,
    }
    entries = _read_entries(path)
    entries.append(entry)
    _write_entries(path, entries)
    return path


def list_entries(date: datetime) -> List[Dict[str, Any]]:
    filename = date.strftime("%Y-%m-%d.json")
    path = STORAGE_DIR / filename
    return _read_entries(path)
