"""Fetch and parse papers from the public arXiv API (Atom feed)."""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass

from .http import fetch

API_URL = "https://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


@dataclass
class Paper:
    id: str
    title: str
    summary: str
    authors: list[str]
    category: str
    published: str
    updated: str
    url: str
    topic: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


def _clean(text: str | None) -> str:
    """Collapse whitespace/newlines that the API leaves inside titles and abstracts."""
    return re.sub(r"\s+", " ", text or "").strip()


def _arxiv_id(raw_id: str) -> str:
    """'http://arxiv.org/abs/2401.01234v2' -> '2401.01234' (version stripped)."""
    tail = raw_id.rsplit("/abs/", 1)[-1]
    return re.sub(r"v\d+$", "", tail)


def parse_feed(xml_text: str, topic: str = "") -> list[Paper]:
    root = ET.fromstring(xml_text)
    papers: list[Paper] = []
    for entry in root.findall("a:entry", NS):
        raw_id = entry.findtext("a:id", default="", namespaces=NS)
        if not raw_id or "/abs/" not in raw_id:
            continue  # the API returns an error entry for bad queries
        title = _clean(entry.findtext("a:title", namespaces=NS))
        if title.lower() == "error":
            continue
        primary = entry.find("arxiv:primary_category", NS)
        papers.append(
            Paper(
                id=_arxiv_id(raw_id),
                title=title,
                summary=_clean(entry.findtext("a:summary", namespaces=NS)),
                authors=[_clean(a.findtext("a:name", namespaces=NS)) for a in entry.findall("a:author", NS)],
                category=primary.get("term", "") if primary is not None else "",
                published=entry.findtext("a:published", default="", namespaces=NS),
                updated=entry.findtext("a:updated", default="", namespaces=NS),
                url=f"https://arxiv.org/abs/{_arxiv_id(raw_id)}",
                topic=topic,
            )
        )
    return papers


def fetch_papers(search_query: str, topic: str, *, max_results: int, user_agent: str) -> list[Paper]:
    params = {
        "search_query": search_query,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "start": 0,
        "max_results": max_results,
    }
    response = fetch(API_URL, params=params, user_agent=user_agent)
    return parse_feed(response.text, topic=topic)


def matches_keywords(paper: Paper, keywords: list[str]) -> bool:
    """True if no keywords are configured, or any keyword appears in title/abstract."""
    if not keywords:
        return True
    haystack = f"{paper.title} {paper.summary}".lower()
    return any(k.lower() in haystack for k in keywords)
