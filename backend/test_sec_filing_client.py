import unittest
from backend.sec_filing_client import filing_url,SECClient
class ClientTests(unittest.TestCase):
    def test_url(self):
        self.assertEqual(filing_url("0000320193","0000320193-25-000001","report.htm"),"https://www.sec.gov/Archives/edgar/data/320193/000032019325000001/report.htm")
    def test_reject_bad_input(self):
        for args in [("0","0000320193-25-000001","report.htm"),("320193","bad","report.htm"),("320193","0000320193-25-000001","../report.htm"),("320193","0000320193-25-000001","https://other.com/a.htm")]:
            with self.assertRaises(ValueError):
                filing_url(*args)
    def test_reject_non_sec(self):
        client=SECClient("Test test@example.com")
        for url in ["https://other.example/a","https://www.sec.gov@other.example/a","https://www.sec.gov/other","http://www.sec.gov/Archives/edgar/data/1/123456789012345678/report.htm"]:
            with self.assertRaises(ValueError):
                client.get(url)
