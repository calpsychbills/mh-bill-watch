import os
import unittest
from unittest.mock import patch

with patch.dict(os.environ, {"GITHUB_REPOSITORY": "example/repo"}):
    from scripts import editorial_handoff as handoff


class ReceiptTest(unittest.TestCase):
    def test_missing_request(self):
        with patch.object(handoff, "requests", return_value=[]):
            self.assertEqual(handoff.outcome()[0], "no confirmed run")

    def test_report_requires_manager_identity_and_known_outcome(self):
        import json
        pr = {"title": handoff.title, "url": "request", "number": 1}
        for author, marker, expected in [
            ("other", "verified live", "no confirmed run"),
            ("manager", "picked up", "incomplete"),
            ("manager", "incomplete", "incomplete"),
            ("manager", "verified live", "completed"),
            ("manager", "no changes", "completed"),
        ]:
            with self.subTest(author=author, marker=marker):
                comments = [[{"user": {"login": author}, "html_url": "report",
                              "body": "Bill Watch: " + marker + "\nreview details"}]]
                with patch.dict(os.environ, {"MANAGER_LOGIN": "manager"}), \
                     patch.object(handoff, "requests", return_value=[pr]), \
                     patch.object(handoff, "run", return_value=json.dumps(comments)):
                    self.assertEqual(handoff.outcome()[0], expected)
