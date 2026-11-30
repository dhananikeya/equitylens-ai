import unittest
from export_data import build_dataset, index_records

class ExportTests(unittest.TestCase):
    def test_source_and_missing_values(self):
        rows = [{"Ticker":"AAA","Company":"Example","Industry":"Software"}, {"Ticker":"BBB","Company":"Other"}]
        summary = {"companies":{"AAA":{"cik":"0000123456","latest_filing":{"form":"10-K","url":"https://www.sec.gov/example"}}}}
        annual = {"AAA":{"revenue":0,"net_income":-10,"cash":None,"filing_url":"https://example.com/invalid"}}
        data = build_dataset(rows, summary, annual)
        a,b = data["companies"]
        self.assertEqual(a["annual"]["values"], {"revenue":0,"net_income":-10})
        self.assertEqual(a["annual"]["source"], "")
        self.assertEqual(a["latestFiling"]["url"], "https://www.sec.gov/example")
        self.assertIsNone(b["annual"])
        self.assertEqual(b["cik"], "")
    def test_index_prefers_curated(self):
        indexed = index_records({"Old (AAA)":{"revenue":1}}, {"New (AAA)":{"revenue":2}})
        self.assertEqual(indexed["AAA"]["revenue"],2)

if __name__ == "__main__":
    unittest.main()
