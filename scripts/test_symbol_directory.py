import unittest
from scripts.refresh_symbol_directory import normalize
class DirectoryTests(unittest.TestCase):
    def test_normalization(self):
        payload={"fields":["cik","name","ticker","exchange"],"data":[[123,"Example","abc","Nasdaq"],[123,"Example","ABC","Nasdaq"],[456,"Other","XYZ","NYSE"],[None,"Invalid","BAD","NYSE"]]}
        rows=normalize(payload,{"ABC"})
        self.assertEqual(len(rows),2)
        self.assertEqual(rows[0]["cik"],"0000000123")
        self.assertTrue(rows[0]["covered"])
        self.assertFalse(rows[1]["covered"])
    def test_schema_guard(self):
        with self.assertRaises(ValueError):
            normalize({"fields":["ticker"],"data":[]},set())
