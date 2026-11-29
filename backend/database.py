"""Embedded analytical database for public EquityLens research snapshots."""
import json
from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "intelligence/src/company-data.json"

def connect(snapshot=SNAPSHOT):
    data = json.loads(Path(snapshot).read_text(encoding="utf-8"))
    db = duckdb.connect(":memory:")
    db.execute("CREATE TABLE companies(ticker VARCHAR PRIMARY KEY, name VARCHAR, sector VARCHAR, industry VARCHAR, cik VARCHAR, payload JSON)")
    db.execute("CREATE TABLE metrics(ticker VARCHAR, category VARCHAR, period VARCHAR, metric VARCHAR, value DOUBLE, source VARCHAR)")
    rows, metrics = [], []
    for c in data["companies"]:
        rows.append((c["ticker"],c["name"],c["sector"],c["industry"],c["cik"],json.dumps(c)))
        for category in ("annual","quarterly","capital"):
            record = c.get(category)
            if record:
                metrics.extend((c["ticker"],category,record.get("period"),key,value,record.get("source")) for key,value in record["values"].items())
    if rows:
        db.executemany("INSERT INTO companies VALUES (?,?,?,?,?,?)",rows)
    if metrics:
        db.executemany("INSERT INTO metrics VALUES (?,?,?,?,?,?)",metrics)
    return db

def company(db,ticker):
    row=db.execute("SELECT payload FROM companies WHERE ticker=?", [ticker.upper()]).fetchone()
    return json.loads(row[0]) if row else None
