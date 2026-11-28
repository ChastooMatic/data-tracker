"""JSON persistence: deduplicated item log and per-day run statistics."""
from __future__ import annotations

import json
from pathlib import Path


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def save_json(path: Path, data) -> None:
    """Write deterministic, diff-friendly JSON so commits only change when data does."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def merge_new(existing: list[dict], incoming: list[dict], max_items: int) -> tuple[list[dict], list[dict]]:
    """Merge `incoming` into `existing` by id.

    Returns (merged, new_items). Merged is newest-first and capped at max_items.
    """
    seen = {item["id"] for item in existing}
    new_items: list[dict] = []
    for item in incoming:
        if item["id"] not in seen:
            seen.add(item["id"])
            new_items.append(item)
    merged = sorted(new_items + existing, key=lambda i: i.get("published", ""), reverse=True)
    return merged[:max_items], new_items


def record_stats(stats: list[dict], date: str, fetched: int, new: int, total: int) -> list[dict]:
    """Upsert one stats row per date (re-running on the same day accumulates `new`)."""
    for row in stats:
        if row["date"] == date:
            row["fetched"] = max(row["fetched"], fetched)
            row["new"] += new
            row["total"] = total
            return stats
    stats.append({"date": date, "fetched": fetched, "new": new, "total": total})
    return stats
