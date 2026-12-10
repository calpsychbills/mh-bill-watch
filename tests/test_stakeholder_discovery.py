import io, sys, unittest, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from stakeholder_discovery import discover,coverage,stable_evidence,queries,analysis_document

class TestDiscovery(unittest.TestCase):
    def setUp(self):
        self.b={"leginfoId":"202720280SB1","number":"SB 1","session":"2027–28","author":"Sen. Example"}
        self.versions={self.b["leginfoId"]:{"version":"v1"}}
        self.today="2026-12-10";self.calls=[]
    def search(self,q):
        self.calls.append(q)
        return [{"title":"Candidate story","url":"https://example.org/1","publisher":"Example","date":self.today}]
    def run_discovery(self,prior=None,search=None,day=None):
        return discover([self.b],self.versions,prior or {},day or self.today,search=search or self.search)
    def test_dedup_and_no_repeat(self):
        first=self.run_discovery();row=first[self.b["leginfoId"]]
        self.assertEqual(len(self.calls),3);self.assertEqual(len(row["leads"]),1)
        self.assertEqual(row["leads"][0]["verification"],"unreviewed_lead")
        second=self.run_discovery(first,day="2026-12-17")
        self.assertEqual(len(self.calls),3)
        self.assertEqual(stable_evidence(row),stable_evidence(second[self.b["leginfoId"]]))
    def test_version_change_and_failure(self):
        first=self.run_discovery();self.versions[self.b["leginfoId"]]["version"]="v2"
        def fail(q):raise OSError("offline")
        second=self.run_discovery(first,fail,"2026-12-17")[self.b["leginfoId"]]
        self.assertEqual(len(second["leads"]),1)
        self.assertEqual(second["scans"]["official"]["status"],"failed")
        self.assertEqual(second["scans"]["official"]["completed_on"],self.today)
        third=self.run_discovery({self.b["leginfoId"]:second},day="2026-12-24")
        self.assertEqual(third[self.b["leginfoId"]]["scans"]["official"]["version"],"v2")
    def test_explicit_role_review(self):
        self.assertEqual(coverage({},"support",True,self.today),"pending")
        row={"role_reviews":{"support":{"outcome":"none_identified","reviewed_on":self.today,"sources":["https://example.org/source"]}}}
        self.assertEqual(coverage(row,"support",True,self.today),"researched_none")
        self.assertEqual(coverage(row,"oppose",True,self.today),"pending")
        self.assertEqual(coverage(row,"support",False,self.today),"pending")
    def test_historical_position(self):
        row={"positions":[{"actor":"Organization","relation":"sponsor","source_url":"https://example.org/source"}]}
        self.assertEqual(coverage(row,"sponsor",False,self.today),"historical")
    def test_bound_and_rotation(self):
        bills=[{**self.b,"leginfoId":str(i),"number":"SB "+str(i)} for i in range(1,21)]
        versions={b["leginfoId"]:{"version":"v1"} for b in bills}
        first=discover(bills,versions,{},self.today,self.search)
        self.assertEqual(len(self.calls),36)
        self.assertEqual(sum(bool(x["last_attempt"]) for x in first.values()),12)
        second=discover(bills,versions,first,"2026-12-17",self.search)
        self.assertEqual(sum(bool(x["last_attempt"]) for x in second.values()),20)
    def test_queries_qualify_bill(self):
        self.assertTrue(all('"SB 1"' in x and '"Example"' in x and "after:2026-12-01" in x for x in queries(self.b).values()))
    def test_analysis_fixture(self):
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,"w") as z:
            z.writestr("analysis.lob","<html><p>REGISTERED SUPPORT</p><p>Example organization</p><p>OPPOSITION</p><p>None on file</p></html>")
        with zipfile.ZipFile(buf) as z:
            doc=analysis_document(z,"analysis.lob")
            self.assertEqual(doc["document_status"],"text_read")
            self.assertTrue(any("Example organization" in x for x in doc["candidate_excerpts"]))
            self.assertEqual(analysis_document(z,"absent")["document_status"],"not_available_in_bulk")
    def test_empty_search_not_negative_review(self):
        result=self.run_discovery(search=lambda q:[])
        self.assertEqual(result[self.b["leginfoId"]]["leads"],[])
        self.assertEqual(coverage({},"sponsor",True,self.today),"pending")
if __name__=="__main__":unittest.main()
