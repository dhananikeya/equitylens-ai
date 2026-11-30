import unittest
from backend.filing_changes import compare
class FilingChangesTests(unittest.TestCase):
    def test_whitespace(self):
        self.assertEqual(compare("Revenue  increased.","Revenue increased.")["changes"],[])
    def test_replace(self):
        result=compare("Business.\n\nOld risk.","Business.\n\nNew risk.")
        self.assertEqual(result["unchangedParagraphs"],1)
        self.assertEqual(result["changes"],[{"type":"replace","previous":["Old risk."],"current":["New risk."]}])
    def test_insertion_and_removal(self):
        self.assertEqual(compare("A","A\n\nB")["changes"][0]["type"],"insert")
        self.assertEqual(compare("A\n\nB","A")["changes"][0]["type"],"delete")
    def test_empty_and_limits(self):
        for text in (" ","x"*120001):
            with self.assertRaises(ValueError): compare(text,"Valid")
