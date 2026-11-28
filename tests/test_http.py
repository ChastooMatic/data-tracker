import pytest
import requests

from tracker import http


class FakeResponse:
    def __init__(self, status, headers=None, text=""):
        self.status_code, self.headers, self.text = status, headers or {}, text

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(str(self.status_code))


def test_retries_then_succeeds(monkeypatch):
    responses = iter([FakeResponse(503), FakeResponse(429, {"Retry-After": "7"}), FakeResponse(200, text="ok")])
    monkeypatch.setattr(http.requests, "get", lambda *a, **k: next(responses))
    waits = []
    result = http.fetch("http://x", sleep=waits.append)
    assert result.text == "ok"
    assert waits == [2.0, 7.0]  # exponential backoff, then Retry-After


def test_gives_up_after_retries(monkeypatch):
    monkeypatch.setattr(http.requests, "get", lambda *a, **k: FakeResponse(500))
    with pytest.raises(http.FetchError):
        http.fetch("http://x", retries=3, sleep=lambda s: None)


def test_non_retryable_4xx_fails_fast(monkeypatch):
    calls = []
    monkeypatch.setattr(http.requests, "get", lambda *a, **k: calls.append(1) or FakeResponse(404))
    with pytest.raises(http.FetchError):
        http.fetch("http://x", sleep=lambda s: None)
    assert len(calls) == 1
