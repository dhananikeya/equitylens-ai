import unittest
from fastapi.testclient import TestClient
from backend.main import app

class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client=TestClient(app)
    def test_snapshot_and_company(self):
        response=self.client.get("/api/snapshot")
        self.assertEqual(response.status_code,200)
        data=response.json()
        self.assertGreater(len(data["companies"]),0)
        sample=data["companies"][0]
        self.assertEqual(self.client.get("/api/companies/"+sample["ticker"]).json(),sample)
    def test_search_and_bounds(self):
        self.assertEqual(self.client.get("/api/companies",params={"limit":201}).status_code,422)
        self.assertLessEqual(len(self.client.get("/api/companies",params={"limit":5}).json()),5)
        self.assertEqual(self.client.get("/api/companies/NOT-A-TICKER").status_code,404)
    def test_peers_and_metrics(self):
        snapshot=self.client.get("/api/snapshot")
        self.assertEqual(snapshot.status_code,200)
        companies=snapshot.json()["companies"]
        sample=next((c for c in companies if c["industry"] and sum(p["industry"]==c["industry"] for p in companies)>1),None)
        self.assertIsNotNone(sample,"Expected at least one company with industry peers")
        ticker=sample["ticker"]
        record=self.client.get("/api/companies/"+ticker)
        self.assertEqual(record.status_code,200)
        self.assertEqual(record.json(),sample)
        response=self.client.get("/api/companies/"+ticker+"/peers")
        self.assertEqual(response.status_code,200)
        expected={p["ticker"] for p in companies if p["industry"]==sample["industry"] and p["ticker"]!=ticker}
        self.assertEqual({p["ticker"] for p in response.json()["companies"]},expected)
        metrics=self.client.get("/api/companies/"+ticker+"/metrics")
        self.assertEqual(metrics.status_code,200)
        expected_metrics={(category,key):value for category in ("annual","quarterly","capital") for key,value in (sample.get(category) or {}).get("values",{}).items()}
        self.assertEqual({(r["category"],r["metric"]):r["value"] for r in metrics.json()},expected_metrics)
