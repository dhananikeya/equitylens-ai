
"""Industry-specific research lenses; never substitute proxy values for disclosed KPIs."""
from math import isfinite

PROFILES = {
    "AXP": ("Payments and lending", [
        ("Card member spending", "Demand and transaction activity", "Reported billed business"),
        ("Net write-off rate", "Realized credit losses", "Reported loan credit statistics"),
        ("Delinquency rate", "Early signs of credit stress", "Reported past-due loan statistics"),
        ("Net interest income", "Lending economics", "Income statement or earnings supplement"),
    ]),
    "JPM": ("Diversified banking", [
        ("Net interest margin", "Interest earned relative to earning assets", "Reported banking supplement"),
        ("Deposits", "Funding base and deposit trends", "Balance sheet or earnings supplement"),
        ("CET1 ratio", "Regulatory capital adequacy", "Reported regulatory capital disclosures"),
        ("Net charge-offs", "Realized credit losses", "Reported credit metrics"),
    ]),
    "NVDA": ("Semiconductors and accelerated computing", [
        ("Data Center revenue", "Demand for accelerated computing", "Reported market-platform revenue"),
        ("Data Center growth", "Change in platform demand", "Comparable market-platform disclosures"),
        ("Inventory", "Supply and demand management", "Balance sheet"),
    ]),
    "TSLA": ("Automotive and energy", [
        ("Vehicle deliveries", "Customer demand and fulfillment", "Reported production and deliveries release"),
        ("Vehicle production", "Manufacturing output", "Reported production and deliveries release"),
        ("Automotive gross margin", "Automotive profitability, not consolidated gross margin", "Automotive segment disclosures"),
        ("Energy storage deployments", "Energy business volumes", "Reported operating statistics"),
    ]),
    "CRWD": ("Subscription cybersecurity", [
        ("Annual recurring revenue (ARR)", "Recurring subscription scale", "Reported ARR definition and value"),
        ("Net new ARR", "Incremental recurring revenue", "Reported ARR disclosures"),
        ("Subscription revenue", "Recognized subscription sales", "Revenue disaggregation"),
    ]),
    "AMZN": ("Retail, cloud and advertising", [
        ("AWS revenue", "Cloud business scale", "AWS segment disclosures"),
        ("AWS operating income", "Cloud business profitability", "AWS segment disclosures"),
        ("Advertising services revenue", "Advertising business scale", "Revenue disaggregation"),
    ]),
    "MSFT": ("Enterprise software and cloud", [
        ("Azure growth", "Cloud demand", "Reported Azure growth, with currency basis"),
        ("Commercial remaining performance obligations", "Contracted future revenue", "Reported commercial RPO"),
        ("Cloud revenue", "Cloud business scale", "Management-defined cloud revenue"),
    ]),
    "AAPL": ("Consumer hardware and services", [
        ("iPhone net sales", "Core hardware business demand", "Product net sales disclosures"),
        ("Services net sales", "Services business scale", "Product and services disclosures"),
        ("Services gross margin", "Services profitability", "Product and services gross margin disclosures"),
    ]),
    "META": ("Advertising and digital platforms", [
        ("Ad impressions", "Advertising volume", "Reported operating statistics"),
        ("Average price per ad", "Advertising pricing", "Reported operating statistics"),
        ("Reality Labs operating loss", "Cost of long-term platform investment", "Segment results"),
    ]),
    "PLTR": ("Enterprise and government software", [
        ("US commercial revenue", "Domestic commercial business scale", "Reported revenue breakdown"),
        ("US government revenue", "Domestic government business scale", "Reported revenue breakdown"),
        ("Customer count", "Customer base expansion", "Reported customer definition and count"),
    ]),
}

def _finite(value):
    try:
        v = float(value)
        return v if isfinite(v) else None
    except (TypeError, ValueError, OverflowError):
        return None

def _ratio(numerator, denominator):
    n, d = _finite(numerator), _finite(denominator)
    return 100*n/d if n is not None and d is not None and d > 0 else None

def available_metrics(ticker, income, annual_cash):
    """Return comparable same-record derived metrics, with explicit period basis."""
    if ticker in {"AXP", "JPM"}:
        # These generic industrial cash-flow ratios can be misleading for lenders.
        return []
    rows = [
        ("Consolidated gross margin", _ratio(income.get("gross_profit"), income.get("revenue")), "Gross profit / revenue", "Selected income statement"),
        ("Consolidated operating margin", _ratio(income.get("operating_income"), income.get("revenue")), "Operating income / revenue", "Selected income statement"),
    ]
    capex = _finite(annual_cash.get("capital_expenditure"))
    operating = _finite(annual_cash.get("operating_cash_flow"))
    if capex is not None and capex <= 0:
        rows.append(("Capex / operating cash flow", _ratio(-capex, operating), "Absolute signed capex / positive operating cash flow", "Annual cash flow statement"))
    return [row for row in rows if row[1] is not None]


def historical_series(records):
    """Only chart explicitly curated comparable series; no implicit name matching."""
    from datetime import date
    groups = {}
    for row in records:
        if not row.get("series_id") or row.get("basis") not in {"Reported", "Calculated"} or _finite(row.get("value")) is None:
            continue
        try:
            date.fromisoformat(row["period_end"])
        except (ValueError, TypeError, KeyError):
            continue
        if not row.get("source_url") or not row.get("unit") or not row.get("metric"):
            continue
        key = (row["series_id"], row["metric"], row["unit"], row["basis"])
        groups.setdefault(key, []).append(row)
    return {key: sorted(rows, key=lambda row: row["period_end"])
            for key, rows in groups.items()
            if len(rows) >= 2 and len({row["period_end"] for row in rows}) == len(rows)}


def comparable_quarter_change(rows, year_over_year=False):
    """Compare only consecutive quarters or approximately one year apart."""
    from datetime import date
    if len(rows) < 2:
        return None
    latest = rows[-1]
    end = date.fromisoformat(latest["period_end"])
    low, high = (350, 380) if year_over_year else (75, 105)
    matches = [row for row in rows[:-1] if low <= (end-date.fromisoformat(row["period_end"])).days <= high]
    if len(matches) != 1:
        return None
    previous = _finite(matches[0]["value"])
    current = _finite(latest["value"])
    if previous is None or current is None or previous <= 0:
        return None
    if latest["unit"].startswith("%"):
        return (current-previous, "percentage points")
    return ((current-previous)/previous*100, "%")
