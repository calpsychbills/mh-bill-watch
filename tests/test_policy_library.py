"""Offline checks for the policy intelligence source registry."""
import json
import unittest
from pathlib import Path
from urllib.parse import urlsplit
from datetime import date

ROOT = Path(__file__).resolve().parents[1]

class PolicyLibraryTests(unittest.TestCase):
    def setUp(self):
        self.registry = json.loads((ROOT / "policy_sources.json").read_text())
        self.sources = self.registry["sources"]

    def test_registry(self):
        self.assertEqual(self.registry["schema"], 1)
        date.fromisoformat(self.registry["updated"])
        self.assertTrue(self.sources)
        urls = set()
        for entry in self.sources:
            with self.subTest(source=entry["name"]):
                for key in ("name", "focus", "category", "cadence"):
                    self.assertTrue(entry[key].strip())
                url = urlsplit(entry["url"])
                self.assertEqual(url.scheme, "https")
                self.assertTrue(url.hostname)
                self.assertIsNone(url.username)
                self.assertIsNone(url.password)
                self.assertNotIn(entry["url"], urls)
                urls.add(entry["url"])
                self.assertIn(entry["cadence"], ("daily", "weekly", "monthly", "quarterly"))
                self.assertIn(entry["status"], ("source-checked", "candidate"))
                if entry["status"] == "source-checked":
                    self.assertLessEqual(date.fromisoformat(entry["checked_on"]), date.fromisoformat(self.registry["updated"]))
                else:
                    self.assertNotIn("checked_on", entry)

    def test_publications(self):
        ids, urls = set(), set()
        for p in self.registry["publications"]:
            for key in ("id", "title", "publisher", "published", "type", "summary", "limitations", "geography", "reviewed_on", "review_scope"):
                self.assertTrue(p[key].strip())
            self.assertNotIn(p["id"], ids)
            self.assertNotIn(p["url"], urls)
            ids.add(p["id"])
            urls.add(p["url"])
            self.assertEqual(urlsplit(p["url"]).scheme, "https")
            date.fromisoformat(p["reviewed_on"])
            self.assertRegex(p["published"], r"^\d{4}(-\d{2}(-\d{2})?)?$")
            self.assertTrue(p["topics"])
            self.assertIsInstance(p["related_bills"], list)
            tracker = json.loads((ROOT / "data.json").read_text())
            bills = {(b["session"], b["id"]): b for b in tracker["bills"]}
            for group in tracker["pastSessions"]:
                bills.update({(group["session"], b["id"]): b for b in group["bills"]})
            seen = set()
            for link in p["related_bills"]:
                key = (link["session"], link["bill_id"])
                self.assertNotIn(key, seen)
                seen.add(key)
                self.assertEqual(link["relationship"], "Topic context")
                self.assertTrue(link["rationale"].strip())
                date.fromisoformat(link["reviewed_on"])
                self.assertIn(key, bills)
                bill = bills[key]
                self.assertEqual(link["number"], bill["number"])
                self.assertIn(link["url"], [s["url"] for s in bill["sources"]])
                self.assertEqual(urlsplit(link["url"]).scheme, "https")

    def test_implementation(self):
        ids = set()
        for p in self.registry.get("implementation", []):
            self.assertNotIn(p["id"], ids)
            ids.add(p["id"])
            for key in ("title", "agency", "scope", "status", "summary", "watch"):
                self.assertTrue(p[key].strip())
            date.fromisoformat(p["checked_on"])
            self.assertIn(p["status"], ("Approved", "Implementation underway", "Statewide rollout documented"))
            self.assertEqual(urlsplit(p["source_url"]).scheme, "https")
            self.assertTrue(p["milestones"])
            for m in p["milestones"]:
                day = date.fromisoformat(m["date"])
                self.assertEqual(urlsplit(m["url"]).scheme, "https")
                self.assertTrue(m["description"].strip())
                if day > date.fromisoformat(p["checked_on"]):
                    self.assertTrue(m["kind"].startswith("Scheduled"))

    def test_policy_briefs(self):
        publications = {p["id"] for p in self.registry["publications"]}
        implementation = {p["id"] for p in self.registry.get("implementation", [])}
        seen = set()
        for brief in self.registry.get("briefs", []):
            self.assertNotIn(brief["id"], seen)
            seen.add(brief["id"])
            for key in ("title", "question", "summary"):
                self.assertTrue(brief[key].strip())
            self.assertTrue(brief["unknowns"])
            self.assertTrue(brief["observations"])
            date.fromisoformat(brief["reviewed_on"])
            for item in [brief] + brief["observations"]:
                pids = set(item.get("publication_ids", []))
                iids = set(item.get("implementation_ids", []))
                self.assertTrue(pids or iids)
                self.assertLessEqual(pids, publications)
                self.assertLessEqual(iids, implementation)
                if item is not brief:
                    self.assertTrue(item["text"].strip())
                    self.assertLessEqual(pids, set(brief["publication_ids"]))
                    self.assertLessEqual(iids, set(brief["implementation_ids"]))

    def test_ui_contract(self):
        html = (ROOT / "index.html").read_text()
        js = (ROOT / "policy-library.js").read_text()
        sw = (ROOT / "sw.js").read_text()
        for id_ in ("t-research", "research", "researchQuery", "researchCategory", "researchStatus", "researchResults", "researchCount", "researchClear"):
            self.assertEqual(html.count('id="' + id_ + '"'), 1)
        self.assertIn('"research","past"', html)
        self.assertLess(html.index('id="t-research"'), html.index('id="t-past"'))
        self.assertRegex(html, r'src="policy-library\.js\?v=\d+" defer')
        self.assertIn("policy_sources.json", sw)
        self.assertIn("policy-library.js", sw)
        self.assertNotIn("innerHTML", js)
        self.assertIn("textContent", js)
        self.assertIn('u.protocol==="https:"', js)

if __name__ == "__main__":
    unittest.main()
