import sys, unittest
from datetime import date
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from editorial_packet import packet

class EditorialPacketTests(unittest.TestCase):
    def test_bounded_dedup_and_mismatch(self):
        state={"triage":{str(i):{"decision":"pending","score":i,"version":"v"} for i in range(40)},"amendments_pending":{}}
        news={"bills":{"ab1":[{"title":"A story","url":"https://example.org/1","date":"2026-12-09"},{"title":"Already reviewed","url":"https://example.org/2"}]},"context":[{"title":"A story!","url":"https://example.org/3","category":"care","date":"2026-12-09"}]}
        out=packet(state,{"date":"2026-12-09","candidates_pending":12},news,{"articles":[{"title":"Already reviewed"}]},{"sources":[]},False,"abc",date(2026,12,9))
        self.assertEqual(out["legislation"]["candidates"]["total"],40)
        self.assertEqual(out["legislation"]["candidates"]["remaining"],15)
        self.assertEqual(out["legislation"]["candidates"]["shown"][0]["leginfoId"],"39")
        self.assertEqual(out["news"]["candidates"]["total"],1)
        self.assertEqual(out["news"]["candidates"]["shown"][0]["categories"],["care"])
        self.assertEqual(len(out["warnings"]),2)
    def test_empty_is_not_missing(self):
        out=packet({},{"date":"2026-12-09","candidates_pending":0},{},{},{"sources":[]},False,"abc",date(2026,12,9))
        self.assertEqual(out["warnings"],[])
