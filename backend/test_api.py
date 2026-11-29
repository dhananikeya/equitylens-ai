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
        record=self.client.get("/api/companies/MDB")
        self.assertEqual(record.status_code,200)
        peers=self.client.get("/api/companies/MDB/peers").json()["companies"]
        self.assertNotIn("MDB",[p["ticker"] for p in peers])
        metrics=self.client.get("/api/companies/MDB/metrics")
        self.assertEqual(metrics.status_code,200)
        self.assertIsInstance(metrics.json(),list)
