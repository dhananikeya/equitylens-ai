"""Export repository-backed company and SEC relationships for Intelligence."""
import csv
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]

def build_dataset(rows, summary):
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
        companies[ticker] = {
            "ticker": ticker, "name": row.get("Company") or ticker,
            "sector": row.get("Sector") or "", "industry": row.get("Industry") or "",
            "country": row.get("Country") or "", "cik": cik if cik.isdigit() else "",
            "latestFiling": {"form": filing.get("form") or "", "date": filing.get("filing_date") or "", "url": url} if filing else None,
            "secStatus": record.get("sec_status") or "Unavailable",
        }
    return {"generatedAt": summary.get("generated_at_utc"), "companies": sorted(companies.values(), key=lambda c: c["ticker"])}

def main():
    with (ROOT / "data/finviz_universe.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    summary = json.loads((ROOT / "data/sec_summary.json").read_text(encoding="utf-8"))
    data = build_dataset(rows, summary)
    if not data["companies"]:
        raise ValueError("Company universe is empty")
    target = ROOT / "intelligence/src/company-data.json"
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Exported {len(data['companies'])} companies")

if __name__ == "__main__":
    main()
