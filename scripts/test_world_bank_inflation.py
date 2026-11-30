import unittest
from scripts.refresh_world_bank_inflation import normalize, INDICATOR, validate

class InflationTests(unittest.TestCase):
    def setUp(self):
        self.countries = [{"id":"USA","name":"United States","region":{"id":"NAC"}},{"id":"WLD","name":"World","region":{"id":"NA","value":"Aggregates"}}]
    def row(self, code="USA", year="2024", value=0):
        return {"countryiso3code":code,"date":year,"value":value,"indicator":{"id":INDICATOR}}
    def test_zero_negative_null_and_aggregate(self):
        _, rows = normalize(self.countries,[self.row(),self.row(year="2023",value=-1),self.row(year="2022",value=None),self.row(code="WLD",value=8)])
        self.assertEqual(rows,{("USA",2024):0,("USA",2023):-1,("USA",2022):None})
    def test_conflict(self):
        with self.assertRaises(ValueError):
            normalize(self.countries,[self.row(),self.row(value=2)])
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            normalize(self.countries,[self.row(value=float("nan"))])
    def test_incomplete(self):
        with self.assertRaises(ValueError):
            validate({}, {})
