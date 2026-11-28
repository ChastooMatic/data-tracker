from tracker.storage import merge_new, record_stats


def item(i, published="2024-01-01"):
    return {"id": i, "published": published}


def test_merge_new_dedupes_and_sorts_newest_first():
    existing = [item("a", "2024-01-01")]
    incoming = [item("a", "2024-01-01"), item("b", "2024-01-03"), item("b", "2024-01-03")]
    merged, new = merge_new(existing, incoming, max_items=10)
    assert [i["id"] for i in new] == ["b"]
    assert [i["id"] for i in merged] == ["b", "a"]


def test_merge_new_caps_size():
    merged, _ = merge_new([], [item(str(n), f"2024-01-{n:02d}") for n in range(1, 6)], max_items=3)
    assert len(merged) == 3
    assert merged[0]["id"] == "5"


def test_record_stats_upserts_by_date():
    stats = record_stats([], "2024-01-01", fetched=10, new=4, total=4)
    stats = record_stats(stats, "2024-01-01", fetched=10, new=2, total=6)
    assert stats == [{"date": "2024-01-01", "fetched": 10, "new": 6, "total": 6}]
