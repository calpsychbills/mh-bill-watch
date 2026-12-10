import sys
import unittest
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from policy_review_queue import review_queue, report

class PolicyReviewQueueTests(unittest.TestCase):
    def test_due_and_scope(self):
        def source(name, status, scope="", checked=None):
            return dict(name=name, url="https://example.org/" + name, category="Test", cadence="weekly", status=status, verification_scope=scope, checked_on=checked)
        registry = {"sources": [source("candidate","candidate"), source("directory","source-checked","directory-confirmed","2026-12-09"), source("old","source-checked","publication page","2026-12-01"), source("recent","source-checked","publication page","2026-12-09"), source("legacy","source-checked","Earlier source check; scope not recorded","2026-12-09")]}
        rows = {s["name"]: s for s in review_queue(registry, date(2026,12,9))}
        self.assertEqual(set(rows), {"candidate","directory","old","legacy"})
        self.assertEqual(rows["old"]["reason"], "review interval reached")
        self.assertEqual(report(registry, date(2026,12,9))["queue_count"],4)
    def test_deadlines_not_outcomes(self):
        registry={"sources":[],"implementation":[{"title":"Test","milestones":[{"kind":"Scheduled deadline","date":"2026-12-10","url":"https://example.org/"}]}]}
        self.assertEqual(report(registry,date(2026,12,9))["implementation_deadline_checks"][0]["days_from_today"],1)
