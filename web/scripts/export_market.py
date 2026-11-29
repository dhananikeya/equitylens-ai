"""Export the repository's undated market universe without implying live quotes."""
import csv,json,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def number(value):
    try:
        n=float(str(value).strip().replace(",","").removesuffix("%"))
        return n if math.isfinite(n) else None
    except (ValueError,TypeError):
        return None
def main():
    with (ROOT/"data/finviz_universe.csv").open(encoding="utf-8-sig",newline="") as f:
        rows=[{"ticker":r["Ticker"],"name":r["Company"],"sector":r["Sector"],"industry":r["Industry"],"price":number(r.get("Price")),"change":number(r.get("Change")),"volume":number(r.get("Volume")),"pe":number(r.get("P/E")),"marketCapRaw":number(r.get("Market Cap"))} for r in csv.DictReader(f) if r.get("Ticker")]
    target=ROOT/"web/generated/market.json"
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps({"asOf":None,"source":"Repository market universe; observation date unavailable","rows":rows},allow_nan=False),encoding="utf-8")
if __name__=="__main__":
    main()
