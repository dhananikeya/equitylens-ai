import unittest
from financial_utils import safe_float, format_money, pct, calc_growth, calc_margin, choose_income_period
from industry_intelligence import available_metrics

class FinancialTests(unittest.TestCase):
    def test_invalid_numbers(self):
        for value in (None, "", "bad", float("nan"), float("inf"), float("-inf")):
            self.assertIsNone(safe_float(value))
            self.assertEqual(format_money(value), "N/A")
            self.assertEqual(pct(value), "N/A")

    def test_growth(self):
        self.assertAlmostEqual(calc_growth(120, 100), 20)
        for baseline in (0, -100, None, float("nan")):
            self.assertIsNone(calc_growth(120, baseline))

    def test_margin(self):
        self.assertAlmostEqual(calc_margin(-20, 100), -20)
        self.assertIsNone(calc_margin(20, 0))
        self.assertIsNone(calc_margin(20, -100))

    def test_period_integrity(self):
        result = choose_income_period({"history":[{"fiscal_year":2025,"revenue":100,"net_income":20}]},
                                      {"latest_quarter":{"revenue":30},"quarter_label":"Q1"},
                                      {})
        self.assertEqual(result["record"]["revenue"],30)
        self.assertNotIn("net_income",result["record"])

    def test_industry_ratios(self):
        self.assertEqual(available_metrics("JPM", {"revenue":100,"gross_profit":40}, {}), [])
        rows = available_metrics("NVDA", {"revenue":100,"gross_profit":40}, {"capital_expenditure":-10,"operating_cash_flow":20})
        self.assertEqual(dict((r[0],r[1]) for r in rows)["Capex / operating cash flow"],50)

if __name__ == "__main__":
    unittest.main()
