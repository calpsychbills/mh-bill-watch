import copy
import datetime as dt
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import tracker

LID = "202720280AB1"
V1, V2, V3 = "20270AB199INT", "20270AB198AMD", "20270AB197AMD"

def bill():
    return {"id":"ab1","number":"AB 1","title":"Mental health","session":"2027–28",
            "leginfoId":LID,"status":"Introduced","stage":1,"overview":"Summary",
            "psychImpact":"Impact","psychImpactLevel":"Low","topics":[],
            "supporters":[],"opponents":[],"actions":[],
            "sources":[{"label":"Official","url":tracker.LEGINFO+LID}]}

def record(version):
    return {"bill_id":LID,"measure":"AB 1","session_year":"20272028","measure_type":"AB",
            "history":[["2026-12-07","Introduced"]],"latest_version_id":version,
            "hearings":[],"versions":[{"date":"2026-12-07"}],"digest":"Mental health"}

def decision(version, kind="reviewed_amendment"):
    return {"leginfoId":LID,"version":version,"decision":kind,"reason":"Reviewed official digest."}

class TrackerTests(unittest.TestCase):
    def test_live_schema(self):
        data = json.loads((Path(__file__).resolve().parents[1]/"data.json").read_text())
        tracker.validate_data(data)

    def test_duplicate_identity_and_wrong_source_rejected(self):
        b = bill()
        tracker.validate_data({"bills":[b]})
        with self.assertRaises(ValueError):
            tracker.validate_data({"bills":[b, dict(b,id="another")]})
        bad = dict(b,sources=[{"url":tracker.LEGINFO+"202520260AB1"}])
        with self.assertRaises(ValueError):
            tracker.validate_data({"bills":[bad]})

    def test_stale_candidate_and_partial_queue(self):
        state = {"triage":{LID:{"decision":"pending","version":V2},
                           "202720280AB2":{"decision":"pending","version":"v"}}}
        data = {"bills":[bill()]}
        self.assertEqual(tracker.apply_decisions(data,state,[decision(V1,"include")],"2026-12-09"),0)
        self.assertEqual(tracker.apply_decisions(data,state,[decision(V2,"exclude")],"2026-12-09"),0)
        self.assertEqual(tracker.apply_decisions(data,state,[decision(V2,"include")],"2026-12-09"),1)
        self.assertEqual(state["triage"]["202720280AB2"]["decision"],"pending")
        self.assertEqual(len(state["decision_history"]),1)

    def test_amendment_retry_and_stale_acknowledgement(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            paths = {k:str(root / v) for k,v in {"DATA":"data.json","STATE":"state.json","TASK":"task.md","RUN":"run.json","DECISIONS":"decisions.json"}.items()}
            with patch.multiple(tracker, **paths):
                tracker.save_data({"bills":[bill()]})
                tracker.save_json(tracker.STATE,{"tracked":{LID:tracker.fingerprint(record(V1))},"triage":{}})
                def ingest(version):
                    z = root/"test.jsonl.gz"
                    with gzip.open(z,"wt",encoding="utf-8") as f:
                        f.write(json.dumps(record(version))+"\n")
                    tracker.cmd_run(SimpleNamespace(today="2026-12-09",zip=str(z),max_candidates=1000,github_output=None))
                    return tracker.load_json(tracker.STATE,{})
                state = ingest(V2)
                self.assertEqual(state["amendments_pending"][LID]["version"],V2)
                self.assertEqual(ingest(V2)["amendments_pending"][LID]["version"],V2)
                self.assertIn(V2,Path(tracker.TASK).read_text())
                state = ingest(V3)
                self.assertEqual(tracker.apply_decisions({"bills":[bill()]},state,[decision(V2)],"2026-12-09"),0)
                self.assertIn(LID,state["amendments_pending"])
                tracker.save_json(tracker.DECISIONS,[decision(V3)])
                tracker.cmd_finalize(None)
                self.assertEqual(tracker.load_json(tracker.STATE,{})["amendments_pending"],{})
                self.assertFalse(Path(tracker.TASK).exists())
                self.assertEqual(ingest(V3)["amendments_pending"],{})

    def test_partial_finalize_keeps_task(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            paths = {k:str(root / v) for k,v in {"DATA":"data.json","STATE":"state.json","TASK":"task.md","RUN":"run.json","DECISIONS":"decisions.json"}.items()}
            with patch.multiple(tracker, **paths):
                tracker.save_data({"bills":[bill()]})
                tracker.save_json(tracker.STATE,{"tracked":{},"triage":{LID:{"decision":"pending","version":V2},"202720280AB2":{"decision":"pending","version":"v"}}})
                Path(tracker.TASK).write_text("Pending")
                tracker.save_json(tracker.DECISIONS,[decision(V2,"include")])
                tracker.cmd_finalize(None)
                self.assertTrue(Path(tracker.TASK).exists())

if __name__ == "__main__":
    unittest.main()
