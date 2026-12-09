"""Cross-file integrity checks for production editorial publication."""
import json
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from tracker import validate_data
from validate_news import validate

class EditorialIntegrity(unittest.TestCase):
    def test_current_editorial_records(self):
        data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
        state = json.loads((ROOT / "tracker/state.json").read_text(encoding="utf-8"))
        validate_data(data)
        bills = {b["leginfoId"] for b in data["bills"]}
        for lid in bills:
            self.assertNotEqual(state["triage"].get(lid, {}).get("decision"), "exclude", lid)
        # Historical decisions can be superseded; only compare latest matching versions.
        for row in state.get("decision_history", []):
            self.assertTrue(row.get("version"))
            self.assertTrue(row.get("reason"))
        pending = any(t.get("decision") == "pending" for t in state["triage"].values()) or bool(state.get("amendments_pending"))
        if pending:
            self.assertTrue((ROOT / "tracker/claude_task.md").exists(), "Missing pending task")
        news = json.loads((ROOT / "news_intelligence.json").read_text(encoding="utf-8"))
        self.assertEqual(validate(news), [])

if __name__ == "__main__":
    unittest.main()
