"""Refresh SEC issuer directory separately from curated research coverage."""
import json, os, re
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT=Path(__file__).resolve().parents[1]
SOURCE="https://www.sec.gov/files/company_tickers_exchange.json"

def normalize(payload, covered):
    fields=payload["fields"]
    if not {"cik","name","ticker","exchange"}.issubset(fields):
        raise ValueError("Unexpected SEC directory schema")
    rows={}
    for values in payload["data"]:
        row=dict(zip(fields,values))
        ticker=str(row["ticker"] or "").strip().upper()
        cik=str(row["cik"] or "").strip()
        if not ticker or not cik.isdigit() or not re.fullmatch(r"[A-Z0-9.\-]{1,24}",ticker):
            continue
        exchange=str(row["exchange"] or "").strip()
        key=(ticker,cik,exchange)
        rows[key]={"ticker":ticker,"name":str(row["name"] or ticker),"cik":cik.zfill(10),"exchange":exchange,"covered":ticker in covered}
    return sorted(rows.values(),key=lambda r:(r["ticker"],r["cik"],r["exchange"]))

def main():
    agent=os.environ.get("SEC_USER_AGENT","").strip()
    if not agent or "@" not in agent:
        raise ValueError("Set SEC_USER_AGENT to a descriptive application and contact email")
    summary=json.loads((ROOT/"data/sec_summary.json").read_text(encoding="utf-8"))
    covered={ticker for ticker,record in summary.get("companies",{}).items() if isinstance(record,dict) and record.get("has_filings") and str(record.get("cik") or "").isdigit()}
    with urlopen(Request(SOURCE,headers={"User-Agent":agent,"Accept":"application/json"}),timeout=35) as response:
        payload=json.load(response)
    rows=normalize(payload,covered)
    if len(rows)<1000:
        raise ValueError("Unexpectedly small SEC directory; preserving previous snapshot")
    target=ROOT/"data/sec_symbol_directory.json"
    tmp=target.with_suffix(".tmp")
    tmp.write_text(json.dumps({"retrievedAt":datetime.now(timezone.utc).isoformat(),"source":SOURCE,"rows":rows},ensure_ascii=False),encoding="utf-8")
    tmp.replace(target)
    print(f"SEC issuer directory: {len(rows)} ticker/CIK/exchange records; {len({r['ticker'] for r in rows if r['covered']})} covered ticker matches")
if __name__=="__main__":
    main()
