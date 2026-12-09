import datetime as dt
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import fetch_news
from validate_news import validate

class NewsTests(unittest.TestCase):
    def test_wrong_state_not_evidence(self):
        a = {"text": "Nevada Senate Bill 1 on health", "source": "Nevada News"}
        self.assertFalse(fetch_news.in_california({"author": "Sen. Blakespear"}, a))
        self.assertFalse(fetch_news.explicit_california(a))

    def test_context_keeps_only_recent_relevant_ca(self):
        now = dt.datetime(2026, 12, 9, tzinfo=dt.timezone.utc)
        def article(title, age):
            return {"title": title, "text": title, "source": "Example",
                    "url": "https://example.com/" + str(age), "date": now-dt.timedelta(days=age)}
        items = [article("California mental health policy", 1),
                 article("Nevada mental health policy", 2),
                 article("California mental health archive", 90),
                 article("California mental health policy", 3)]
        with patch.object(fetch_news, "CONTEXT_QUERIES", [("care", "query", "mental health")]), patch.object(fetch_news, "search", return_value=items), patch.object(fetch_news.time, "sleep"):
            rows, log = fetch_news.context_news([], now)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["verification"], "headline")
        self.assertEqual(log["failed"], [])

    def test_failed_search_preserves_recent_context(self):
        now = dt.datetime(2026, 12, 9, tzinfo=dt.timezone.utc)
        old = [{"title":"California mental health", "url":"https://example.com/a", "date":"2026-12-08", "category":"care"}]
        with patch.object(fetch_news, "CONTEXT_QUERIES", [("care","query","mental health")]), patch.object(fetch_news, "search", side_effect=OSError("offline")):
            rows, log = fetch_news.context_news(old, now)
        self.assertEqual(rows, old)
        self.assertEqual(log["failed"], ["care"])

    def test_reviewed_schema(self):
        article = dict(title="Policy article", source="Publisher", url="https://example.com/a", date="2026-12-08", verifiedAt="2026-12-09", verification="reviewed", kind="direct", category="care", relevance="High", summary="Policy context.", billIds=["202720280AB1"])
        self.assertEqual(validate({"updated":"2026-12-09","articles":[article]}), [])
        self.assertTrue(validate({"updated":"2026-12-09","articles":[dict(article,billIds=[])]}))
        self.assertTrue(validate({"updated":"2026-12-09","articles":[article,article]}))
        self.assertEqual(validate({"updated":None,"articles":[]}), [])

if __name__ == "__main__":
    unittest.main()
