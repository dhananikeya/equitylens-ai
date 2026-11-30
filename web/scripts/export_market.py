"""Export SEC issuer metadata only; no unapproved market quotations."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def main():
    summary=json.loads((ROOT/"data/sec_summary.json").read_text(encoding="utf-8"))
    rows=[]
    for ticker,record in sorted(summary.get("companies",{}).items()):
        if not isinstance(record,dict) or not str(record.get("cik") or "").isdigit() or not record.get("entity_name"):
            continue
        rows.append({"ticker":ticker,"name":record["entity_name"],"sector":"","industry":"","price":None,"change":None,"volume":None,"pe":None,"marketCapRaw":None})
    target=ROOT/"web/generated/market.json"
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps({"asOf":summary.get("generated_at_utc"),"source":"Stored SEC issuer metadata; market quotations disabled pending permissions","rows":rows},allow_nan=False),encoding="utf-8")
if __name__=="__main__":
    main()
