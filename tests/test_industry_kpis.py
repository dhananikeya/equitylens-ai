"""Validate curated KPI records without network requests."""
import json
import math
import unittest
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

from industry_intelligence import PROFILES

class IndustryKpiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).resolve().parents[1] / "data" / "industry_kpis.json").read_text(encoding="utf-8"))

    def test_flagship_coverage(self):
        self.assertEqual(set(self.data), set(PROFILES))
        self.assertTrue(all(self.data.values()))

    def test_record_integrity(self):
        for ticker, rows in self.data.items():
            seen = set()
            for row in rows:
                with self.subTest(ticker=ticker, metric=row.get("metric")):
                    for field in ("metric", "unit", "period", "period_end", "published", "source_url", "basis"):
                        self.assertIsInstance(row[field], str)
                        self.assertTrue(row[field].strip())
                    self.assertIn(type(row["value"]), (int, float))
                    self.assertTrue(math.isfinite(row["value"]))
                    self.assertLessEqual(date.fromisoformat(row["period_end"]), date.fromisoformat(row["published"]))
                    source = urlsplit(row["source_url"])
                    self.assertEqual(source.scheme, "https")
                    self.assertTrue(source.hostname)
                    self.assertIn(row["basis"], ("Reported", "Calculated"))
                    if row["basis"] == "Calculated":
                        self.assertTrue(row.get("formula"))
                    key = (row["metric"], row["period_end"], row["unit"])
                    self.assertNotIn(key, seen)
                    seen.add(key)

if __name__ == "__main__":
    unittest.main()
