"""Export repository-backed company and SEC relationships for Intelligence."""
import csv
import json
import math
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]

def sec_url(value):
    parsed = urlparse(value or "")
    return value if parsed.scheme == "https" and parsed.hostname in {"www.sec.gov", "sec.gov"} else ""

def index_records(*datasets):
    result = {}
    for dataset in datasets:
        for key, record in dataset.items():
            if not isinstance(record, dict):
                continue
            match = re.search(r"\(([^()]+)\)\s*$", key)
            ticker = str(record.get("ticker") or (match.group(1) if match else "")).strip().upper()
            if ticker:
                result[ticker] = record
    return result

def numbers(record, fields):
    return {k: record[k] for k in fields if type(record.get(k)) in (int, float) and math.isfinite(record[k])}

FIELDS = ("revenue", "gross_profit", "operating_income", "net_income", "cash", "assets")

def build_dataset(rows, summary, annual=None, quarterly=None, analysis=None):
    annual, quarterly, analysis = annual or {}, quarterly or {}, analysis or {}
    companies = {}
    sec = summary.get("companies", {})
    for row in rows:
        ticker = (row.get("Ticker") or "").strip().upper()
        if not ticker or ticker in companies:
            continue
        record = sec.get(ticker) or {}
        filing = record.get("latest_filing") or {}
        url = filing.get("url") or ""
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.hostname not in {"www.sec.gov", "sec.gov"}:
            url = ""
        cik = str(record.get("cik") or "")
        a, q, risk = annual.get(ticker, {}), quarterly.get(ticker, {}), analysis.get(ticker, {})
        capital = a.get("capital_structure") or {}
        companies[ticker] = {
            "ticker": ticker, "name": row.get("Company") or ticker,
            "sector": row.get("Sector") or "", "industry": row.get("Industry") or "",
            "country": row.get("Country") or "", "cik": cik if cik.isdigit() else "",
            "latestFiling": {"form": filing.get("form") or "", "date": filing.get("filing_date") or "", "url": url} if filing else None,
            "secStatus": record.get("sec_status") or "Unavailable",
            "annual": {"period": a.get("fiscal_year_end"), "source": sec_url(a.get("filing_url")), "values": numbers(a, FIELDS)} if a else None,
            "quarterly": {"period": q.get("period_end"), "label": q.get("quarter_label"), "source": sec_url(q.get("source_filing")), "values": numbers(q.get("latest_quarter") or {}, FIELDS), "priorYear": numbers(q.get("prior_year_quarter") or {}, FIELDS)} if q else None,
            "capital": {"period": capital.get("balance_sheet_as_of"), "source": sec_url(capital.get("source_filing")), "values": numbers(capital, ("total_debt", "cash_and_investments"))} if capital else None,
            "research": {"businessModel": risk.get("business_model"), "risks": [x for x in (risk.get("key_risk_themes") or []) if isinstance(x, str)], "source": sec_url(risk.get("source_filing"))} if risk else None,
        }
    return {"generatedAt": summary.get("generated_at_utc"), "companies": sorted(companies.values(), key=lambda c: c["ticker"])}

def main():
    with (ROOT / "data/finviz_universe.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    summary = json.loads((ROOT / "data/sec_summary.json").read_text(encoding="utf-8"))
    def load(name):
        return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
    def merged(name):
        return index_records(load("generated_" + name), load(name))
    data = build_dataset(rows, summary, merged("company_metrics.json"), merged("company_quarterly.json"), merged("company_analysis.json"))
    if not data["companies"]:
        raise ValueError("Company universe is empty")
    target = ROOT / "intelligence/src/company-data.json"
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Exported {len(data['companies'])} companies")

if __name__ == "__main__":
    main()
