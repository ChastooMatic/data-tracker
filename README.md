# Automated Data Tracker (GitHub Actions)

A self-updating data pipeline that runs entirely on GitHub Actions, with no server and no cost. Every day it fetches the latest ML papers from the public arXiv API, cleans and deduplicates them, and commits updated JSON logs and Markdown digests back to this repo.

**Latest digest:** [`reports/latest.md`](reports/latest.md)

## How it works

```
cron (daily) ──► GitHub Actions runner
                    │
                    ├─ fetch   arXiv Atom API (retries, backoff, Retry-After, polite delay)
                    ├─ clean   normalize whitespace, strip versions, filter by keywords
                    ├─ store   data/papers.json (deduped by arXiv ID), data/stats.json (per-run counts)
                    ├─ report  reports/YYYY-MM-DD.md + reports/latest.md
                    └─ commit  only if something changed, pushed back by github-actions[bot]
```

## Engineering notes

- **Resilient fetching:** exponential backoff on timeouts, connection errors, 429 and 5xx; honors `Retry-After`; fails fast on other 4xx (`tracker/http.py`).
- **Rate-limit friendly:** configurable delay between requests, identifying `User-Agent`, bounded result counts.
- **Partial failure tolerance:** one failing query doesn't lose the others. If *all* fail, the job exits non-zero so GitHub emails you, and no data is touched.
- **Idempotent and diff-friendly:** dedupe by ID, deterministic JSON output, and the commit step is skipped when nothing changed. Re-running the same day is safe.
- **CI/CD hygiene:** least-privilege `permissions`, `concurrency` guard so runs never overlap, job timeout, pip caching, separate test workflow.
- **Tested:** parsing, dedupe, stats and retry logic are covered by unit tests (no network needed).

## Configure

Edit `config.json`:

| Key | Meaning |
|---|---|
| `queries` | List of `{name, search_query}`. Uses [arXiv query syntax](https://info.arxiv.org/help/api/user-manual.html#query_details), e.g. `cat:cs.LG` or `all:"graph neural network"` |
| `keywords` | Optional. Keep only papers whose title/abstract contains any of these. Empty means keep all |
| `max_results_per_query` | Newest N papers per query per run |
| `max_stored_items` | Cap on `data/papers.json` size |
| `request_delay_seconds` | Pause between queries (arXiv asks for about 3s) |
| `user_agent` | Replace `YOUR_USERNAME` with your GitHub username |

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python -m pytest -q          # run tests
python -m tracker.main       # fetch + write data/ and reports/
```

## Extending to other data sources

The pipeline is source-agnostic: a source only needs to return a list of dicts with `id`, `published` and display fields.

- **Price drops (books/gear):** add `tracker/prices.py` that fetches a product page or API you're permitted to use, and store `{id, price, checked_at}`. Report only when the price falls below the previous minimum. Check each site's terms of service and robots.txt first.
- **Train seat availability:** IRCTC has no public API and its terms restrict automated scraping, so prefer a source that permits it. Don't hammer it.

## Project layout

```
.github/workflows/update.yml   scheduled data job
.github/workflows/ci.yml       tests on push/PR
tracker/                       http.py, arxiv.py, storage.py, report.py, main.py
tests/                         unit tests + sample feed
data/                          papers.json, stats.json (bot-maintained)
reports/                       Markdown digests (bot-maintained)
config.json                    what to track
```

## License

MIT
