from pathlib import Path

from tracker.arxiv import matches_keywords, parse_feed

FEED = (Path(__file__).parent / "sample_feed.xml").read_text(encoding="utf-8")


def test_parse_feed_cleans_and_skips_error_entries():
    papers = parse_feed(FEED, topic="ML")
    assert [p.id for p in papers] == ["2401.01234", "2401.05555"]
    first = papers[0]
    assert first.title == "A Very Long Title About Transformers"
    assert first.summary == "We study attention mechanisms in depth."
    assert first.authors == ["Ada Lovelace", "Alan Turing"]
    assert first.category == "cs.LG"
    assert first.url == "https://arxiv.org/abs/2401.01234"
    assert first.topic == "ML"


def test_keyword_filter():
    paper = parse_feed(FEED)[0]
    assert matches_keywords(paper, [])
    assert matches_keywords(paper, ["transformers"])
    assert not matches_keywords(paper, ["reinforcement"])
