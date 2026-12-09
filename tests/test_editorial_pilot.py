"""Temporary integration test for the Dec 9 editorial pilot. Never merge this branch."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tracker
from validate_news import validate


class EditorialPilot(unittest.TestCase):
    def test_real_batch_finalize_without_modifying_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            paths = {}
            for key, rel in {"DATA":"data.json", "STATE":"tracker/state.json", "TASK":"tracker/claude_task.md", "DECISIONS":"tracker/decisions.json"}.items():
                dest = tmp / Path(rel).name
                shutil.copy(ROOT / rel, dest)
                paths[key] = str(dest)
            before = json.loads(Path(paths["STATE"]).read_text())
            pending_before = sum(x["decision"] == "pending" for x in before["triage"].values())
            self.assertEqual(before["triage"]["202720280AB60"]["version"], "20270AB6099INT")
            with patch.multiple(tracker, **paths):
                tracker.cmd_finalize(None)
            after = json.loads(Path(paths["STATE"]).read_text())
            self.assertEqual(after["triage"]["202720280AB60"]["decision"], "include")
            self.assertEqual(after["decision_history"][-1]["version"], "20270AB6099INT")
            self.assertEqual(sum(x["decision"] == "pending" for x in after["triage"].values()), pending_before - 1)
            self.assertTrue(Path(paths["TASK"]).exists())
            self.assertFalse(Path(paths["DECISIONS"]).exists())
            self.assertEqual(len(json.loads(Path(paths["DATA"]).read_text())["bills"]), 58)

    def test_actual_curated_article(self):
        news = json.loads((ROOT / "news_intelligence.json").read_text())
        self.assertEqual(validate(news), [])
        self.assertEqual(len(news["articles"]), 1)
        self.assertEqual(news["articles"][0]["verification"], "reviewed")

if __name__ == "__main__":
    unittest.main()
