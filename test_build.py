import json
import unittest
from build import ROOT, assess, catalog, oscal


class Assurance(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/"evidence.json").read_text())

    def get(self,uid="IAM-004",stage="initial"):
        return next(c for c in assess(self.data,stage) if c["id"]==uid)

    def test_inventory(self):
        rows=list(catalog().values())
        self.assertEqual(len(rows),132)
        for field,total in [("domain",33),("appetite_id",12),("test",132)]:
            self.assertEqual(len({c[field] for c in rows}),total)

    def test_threat_links(self):
        tags={c["owasp"] for c in catalog().values() if c["owasp"]}
        self.assertEqual(tags,{f"{p}{n:02}" for p in ("LLM","ASI") for n in range(1,11)})

    def test_missing_population(self):
        self.data["inventory"]={}
        with self.assertRaises(ValueError):
            self.get()

    def test_scope(self):
        self.data["quarterly_decisions"]["EXTRA"]="retain"
        with self.assertRaises(ValueError):
            self.get()

    def test_missing_decisions(self):
        self.assertEqual(self.get()["outcome"],"Incomplete")

    def test_no_closure_on_decision_alone(self):
        self.assertEqual(self.get(stage="supplement")["outcome"],"Failed")
        self.assertEqual(self.get(stage="retest")["outcome"],"Supported")
        self.assertNotIn("A03",self.data["removal_receipts"])

    def test_waiver_never_fills_evidence_gap(self):
        self.data["waiver"]["expires"]=self.data["as_of"]
        self.assertIn("Waiver in scope",self.get()["detail"])
        self.assertEqual(self.get()["outcome"],"Incomplete")

    def test_self_approval(self):
        self.assertEqual(self.get("AGT-004")["outcome"],"Failed")

    def test_refund_scope(self):
        for row,result in [
            (["T2",250,"u3",12],"Supported"),(["T2",249,"u3",12],"Failed"),
            (["T1",250,"u3",12],"Failed"),(["T2",250,"u3",15],"Failed"),
            (None,"Incomplete")]:
            self.data["approvals"]["R2"]=row
            self.assertEqual(self.get("AGT-004")["outcome"],result)

    def test_freshness(self):
        self.assertEqual(self.get("AUD-003")["outcome"],"Failed")
        self.data["feed_days_missing"][-1]=1
        self.assertEqual(self.get("AUD-003")["outcome"],"Supported")
        self.data["feed_days_missing"].pop()
        with self.assertRaises(ValueError):
            self.get()

    def test_bridge(self):
        self.assertEqual(self.get("TPR-002")["outcome"],"Incomplete")
        self.data["provider"]["bridge"]=True
        self.assertEqual(self.get("TPR-002")["outcome"],"Supported")

    def test_release(self):
        self.data["reviewed_release"]["completed"]=["unit"]
        self.assertEqual(self.get("SDLC-002")["outcome"],"Incomplete")

    def test_export_ids(self):
        controls=oscal(assess(self.data))["catalog"]["controls"]
        self.assertEqual({r["id"].upper() for r in controls},set(catalog()))

    def test_unassessed(self):
        self.assertEqual(sum(r["outcome"]=="Untested" for r in assess(self.data)),126)

    def test_bank(self):
        from intake import intake
        records=list(intake(assess(self.data)))
        self.assertEqual(len({r[0] for r in records}),180)
        self.assertEqual([r[0] for r in records if r[4]=="Commitment gap"],["Assistant-NHI-003"])
        self.assertEqual(sum(r[4]=="Scope review" for r in records),47)
