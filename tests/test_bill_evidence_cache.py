import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from bill_evidence_cache import build, CACHE, REVIEWS


class EvidenceCacheTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.lid = "202720280SB1"
        self.today = "2026-12-10"
        self.bill = {"id":"sb1","leginfoId":self.lid,"number":"SB 1","session":"2027–28",
                     "title":"CARE Act","author":"Sen. Example","status":"Introduced","stage":1,
                     "topics":["crisis"],"supporters":[],"opponents":[],"sources":[]}
        self.state = {"tracked":{self.lid:{"version":"v1"}},"amendments_pending":{}}
        self.news = {"updated":self.today+" 06:45 PT","bills":{"sb1":[
            {"title":"SB 1 introduced","source":"News","date":self.today,"url":"https://example.org/1"}]},
            "log":{"sb1":{"searches":2,"failed":0}}}
        self.official = {self.lid:{"version":"v1","source_url":"https://downloads.leginfo.legislature.ca.gov/file.zip",
                         "source_modified":self.today+"T00:00:00+00:00","authors":[{"name":"Example","role":"LEAD_AUTHOR","house":"SENATE"}],
                         "analyses":[],"hearings":[]}}
        self.write("data.json", {"bills":[self.bill],"updated":"Dec. 10, 2026"})
        self.write("tracker/state.json",self.state)
        self.write("tracker/last_run.json",{"date":self.today})
        self.write("news.json",self.news)
        self.write("news_intelligence.json",{"updated":self.today,"articles":[]})

    def write(self, path, obj):
        p = self.root / path
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(json.dumps(obj),encoding="utf-8")

    def run_cache(self, official=True, today=None):
        return build(self.root,today or self.today,"abc",self.official if official else None)

    def test_baseline_and_unverified_news(self):
        cache, queue = self.run_cache()
        b = cache["bills"][self.lid]
        self.assertEqual(b["headlines"][0]["verification"],"headline_candidate")
        self.assertTrue(b["official_current_at_build"])
        self.assertIn("never_people_reviewed",queue["queue"][0]["reasons"])
        self.assertEqual(cache["author_index"]["Example"][0]["leginfoId"],self.lid)
        self.assertEqual(b["reviewed_articles"],[])

    def test_incremental_and_failed_refresh(self):
        first, _ = self.run_cache()
        self.write(CACHE,first)
        self.news["bills"]["sb1"] = []
        self.news["log"]["sb1"]["failed"] = 2
        self.write("news.json",self.news)
        second, queue = self.run_cache(False)
        b = second["bills"][self.lid]
        self.assertEqual(b["headlines"],first["bills"][self.lid]["headlines"])
        self.assertEqual(b["official"],first["bills"][self.lid]["official"])
        self.assertFalse(b["official_current_at_build"])
        self.assertIn("news_collection_incomplete",queue["queue"][0]["reasons"])
        self.assertEqual(b["evidence_fingerprint"],first["bills"][self.lid]["evidence_fingerprint"])

    def test_exact_version_review_and_amendment(self):
        first, _ = self.run_cache()
        self.write(CACHE,first)
        self.write(REVIEWS,{"schema":1,"bills":{self.lid:{"version":"v1","reviewed_on":self.today,
            "evidence_fingerprint":first["bills"][self.lid]["evidence_fingerprint"],"sources":["https://example.org/official"]}}})
        _, queue = self.run_cache()
        self.assertEqual(queue["review_due_count"],0)
        self.state["tracked"][self.lid]["version"]="v2"
        self.state["amendments_pending"][self.lid]={"version":"v2"}
        self.write("tracker/state.json",self.state)
        _, queue = self.run_cache()
        self.assertIn("pending_amendment",queue["queue"][0]["reasons"])
        self.assertIn("review_version_changed",queue["queue"][0]["reasons"])

    def test_reused_local_id_does_not_inherit_old_news(self):
        first,_ = self.run_cache()
        self.write(CACHE,first)
        new_id="202920300SB1"
        self.bill["leginfoId"]=new_id
        self.bill["session"]="2029–30"
        self.write("data.json",{"bills":[self.bill]})
        second,queue=self.run_cache(False)
        self.assertFalse(second["bills"][self.lid]["active"])
        self.assertEqual(second["bills"][new_id]["headlines"],[])
        self.assertIn("reused_local_id_news_withheld",queue["queue"][0]["reasons"])

    def test_duplicate_identity_fails_closed(self):
        self.write("data.json",{"bills":[self.bill,self.bill]})
        with self.assertRaises(ValueError):
            self.run_cache()

    def test_reviewed_news_requires_official_id(self):
        self.write("news_intelligence.json",{"articles":[
            {"title":"Verified","url":"https://example.org/verified","verification":"reviewed","billIds":[self.lid]},
            {"title":"Unrelated","url":"https://example.org/other","verification":"reviewed","billIds":["202520260SB1"]}]})
        cache,_=self.run_cache()
        self.assertEqual([a["title"] for a in cache["bills"][self.lid]["reviewed_articles"]],["Verified"])


if __name__ == "__main__":
    unittest.main()
