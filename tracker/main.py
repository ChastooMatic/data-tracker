"""Entry point: python -m tracker.main"""
from __future__ import annotations

import argparse
import logging
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from . import arxiv, report, storage
from .http import FetchError

log = logging.getLogger("tracker")


def run(config_path: Path, root: Path, today: str | None = None) -> int:
    config = storage.load_json(config_path, None)
    if config is None:
        log.error("Could not read config at %s", config_path)
        return 2

    today = today or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    data_dir, reports_dir = root / "data", root / "reports"
    papers = storage.load_json(data_dir / "papers.json", [])
    stats = storage.load_json(data_dir / "stats.json", [])

    fetched: list[dict] = []
    failures = 0
    queries = config["queries"]

    for i, q in enumerate(queries):
        if i:  # arXiv asks clients to wait ~3s between requests
            time.sleep(config.get("request_delay_seconds", 3))
        try:
            results = arxiv.fetch_papers(
                q["search_query"],
                q["name"],
                max_results=config.get("max_results_per_query", 50),
                user_agent=config.get("user_agent", "data-tracker/1.0"),
            )
        except FetchError as exc:
            failures += 1
            log.error("Query %r failed: %s", q["name"], exc)
            continue
        keywords = config.get("keywords", [])
        kept = [p.to_dict() for p in results if arxiv.matches_keywords(p, keywords)]
        log.info("%s: %d fetched, %d kept", q["name"], len(results), len(kept))
        fetched.extend(kept)

    if failures == len(queries):
        log.error("All queries failed; leaving data untouched.")
        return 1  # fail the workflow so you get notified

    merged, new_items = storage.merge_new(papers, fetched, config.get("max_stored_items", 5000))
    stats = storage.record_stats(stats, today, len(fetched), len(new_items), len(merged))

    storage.save_json(data_dir / "papers.json", merged)
    storage.save_json(data_dir / "stats.json", stats)

    if new_items:
        digest = report.render_digest(today, new_items, stats)
        reports_dir.mkdir(parents=True, exist_ok=True)
        (reports_dir / f"{today}.md").write_text(digest, encoding="utf-8")
        (reports_dir / "latest.md").write_text(digest, encoding="utf-8")

    log.info("Done: %d new, %d total stored, %d query failure(s)", len(new_items), len(merged), failures)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch arXiv papers and update reports.")
    parser.add_argument("--config", type=Path, default=Path("config.json"))
    parser.add_argument("--root", type=Path, default=Path("."), help="repo root containing data/ and reports/")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    sys.exit(run(args.config, args.root))


if __name__ == "__main__":
    main()
