"""HTTP client with retries, exponential backoff and Retry-After support."""
from __future__ import annotations

import logging
import time

import requests

log = logging.getLogger(__name__)

RETRY_STATUS = {429, 500, 502, 503, 504}


class FetchError(RuntimeError):
    """Raised when a URL could not be fetched after all retries."""


def _retry_after_seconds(response: requests.Response) -> float | None:
    value = response.headers.get("Retry-After")
    if value and value.isdigit():
        return float(value)
    return None


def fetch(
    url: str,
    params: dict | None = None,
    *,
    user_agent: str = "data-tracker/1.0",
    retries: int = 5,
    backoff: float = 2.0,
    timeout: float = 30.0,
    max_wait: float = 120.0,
    sleep=time.sleep,
) -> requests.Response:
    """GET `url`, retrying transient failures with exponential backoff.

    Retries on connection errors, timeouts and 429/5xx responses. Honors the
    Retry-After header when the server sends one. Raises FetchError when out
    of attempts, or immediately on non-retryable 4xx responses.
    """
    headers = {"User-Agent": user_agent}
    last_error = "unknown error"

    for attempt in range(1, retries + 1):
        wait = min(backoff**attempt, max_wait)
        try:
            response = requests.get(url, params=params, headers=headers, timeout=timeout)
        except (requests.ConnectionError, requests.Timeout) as exc:
            last_error = f"{type(exc).__name__}: {exc}"
        else:
            if response.status_code not in RETRY_STATUS:
                try:
                    response.raise_for_status()
                except requests.HTTPError as exc:
                    raise FetchError(f"HTTP {response.status_code} for {url}") from exc
                return response
            last_error = f"HTTP {response.status_code}"
            retry_after = _retry_after_seconds(response)
            if retry_after is not None:
                wait = min(retry_after, max_wait)

        if attempt < retries:
            log.warning("Attempt %d/%d failed (%s); retrying in %.0fs", attempt, retries, last_error, wait)
            sleep(wait)

    raise FetchError(f"Giving up on {url} after {retries} attempts: {last_error}")
