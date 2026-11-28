"""Render Markdown reports."""
from __future__ import annotations

from collections import defaultdict

MAX_SUMMARY_CHARS = 400


def _shorten(text: str, limit: int = MAX_SUMMARY_CHARS) -> str:
    return text if len(text) <= limit else text[: limit - 1].rsplit(" ", 1)[0] + "…"


def render_digest(date: str, new_papers: list[dict], stats: list[dict]) -> str:
    lines = [f"# arXiv Daily Digest: {date}", ""]
    lines.append(f"**{len(new_papers)} new paper(s)** since the last run.")
    lines.append("")

    by_topic: dict[str, list[dict]] = defaultdict(list)
    for paper in new_papers:
        by_topic[paper.get("topic") or "Other"].append(paper)

    for topic in sorted(by_topic):
        lines += [f"## {topic} ({len(by_topic[topic])})", ""]
        for p in by_topic[topic]:
            authors = ", ".join(p["authors"][:3]) + (" et al." if len(p["authors"]) > 3 else "")
            lines.append(f"- **[{p['title']}]({p['url']})**  ")
            lines.append(f"  _{authors}_ · `{p['category']}` · {p['published'][:10]}  ")
            lines.append(f"  {_shorten(p['summary'])}")
        lines.append("")

    recent = stats[-7:]
    if recent:
        lines += ["## Last 7 runs", "", "| Date | Fetched | New | Total stored |", "|---|---:|---:|---:|"]
        for row in recent:
            lines.append(f"| {row['date']} | {row['fetched']} | {row['new']} | {row['total']} |")
        lines.append("")

    return "\n".join(lines)
