import unittest
from backend.filing_extraction import extract_risk_factors

BODY = "A hypothetical risk disclosure describes uncertainty and potential adverse effects on operations. " * 12
def document(body=BODY):
    return "<html><body><p>Item 1A. Risk Factors</p><p>12</p><p>Item 1B. Unresolved Staff Comments</p><h2>Item 1A.</h2><h2>Risk Factors</h2><p>"+body+"</p><p>Item 1B. Unresolved Staff Comments</p></body></html>"

class FilingExtractionTests(unittest.TestCase):
    def test_toc_and_split_heading(self):
        result=extract_risk_factors(document())
        self.assertEqual(result["status"],"extracted")
        self.assertEqual(result["text"],BODY.strip())
    def test_missing_boundary(self):
        self.assertEqual(extract_risk_factors("<p>Item 1A. Risk Factors</p><p>"+BODY+"</p>")["status"],"review_required")
    def test_ambiguous(self):
        self.assertEqual(extract_risk_factors(document()+document())["status"],"review_required")
    def test_hidden_and_script(self):
        result=extract_risk_factors(document("<script>DO NOT SHOW</script><ix:hidden>HIDDEN</ix:hidden>"+BODY))
        self.assertEqual(result["text"],BODY.strip())
    def test_short_section(self):
        self.assertEqual(extract_risk_factors(document("Short disclosure."))["status"],"review_required")
    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            extract_risk_factors(None)
