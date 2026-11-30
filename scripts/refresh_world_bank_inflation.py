"""Fetch and validate World Bank annual CPI inflation. No private API key."""
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

INDICATOR = "FP.CPI.TOTL.ZG"
BASE = "https://api.worldbank.org/v2"
def fetch(path):
    rows = []
    page = 1
    while True:
        sep = "&" if "?" in path else "?"
        req = Request(BASE + path + sep + f"format=json&per_page=1000&page={page}", headers={"User-Agent": "EquityLens educational research"})
        with urlopen(req, timeout=45) as response:
            payload = json.load(response)
        if not isinstance(payload, list) or len(payload) != 2 or not isinstance(payload[1], list):
            raise ValueError("Unexpected API response")
        meta, batch = payload
        if int(meta["page"]) != page:
            raise ValueError("Unexpected page number")
        rows.extend(batch)
        if page >= int(meta["pages"]):
            if len(rows) != int(meta["total"]):
                raise ValueError("Incomplete response")
            return rows
        page += 1
        if page > 100:
            raise ValueError("Unexpected pagination")

def normalize(countries, observations):
    allowed = {c["id"]: c["name"] for c in countries if c.get("region", {}).get("id") not in (None, "", "NA") and c.get("region", {}).get("value") != "Aggregates"}
    result = {}
    for row in observations:
        code = row.get("countryiso3code")
        if code not in allowed:
            continue
        if row.get("indicator", {}).get("id") != INDICATOR:
            raise ValueError("Unexpected indicator")
        year = int(row["date"])
        if not 2015 <= year <= 2025:
            raise ValueError("Unexpected observation year")
        value = row["value"]
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value)):
            raise ValueError("Invalid observation")
        key = (code, year)
        if key in result and result[key] != value:
            raise ValueError("Conflicting duplicate")
        result[key] = value
    return allowed, result

def validate(allowed, result):
    coverage = {year: sum(y == year and value is not None for (_, y), value in result.items()) for year in range(2015, 2026)}
    if len(allowed) < 180 or coverage[2023] < 140 or coverage[2024] < 140:
        raise ValueError(f"Insufficient coverage: {coverage}")
    for year, expected in [(2023, 4.1), (2024, 2.9)]:
        actual = result.get(("USA", year))
        if actual is None or abs(actual - expected) > 0.25:
            raise ValueError(f"US reference check failed for {year}: {actual}")
    return coverage

def main():
    allowed, result = normalize(fetch("/country?"), fetch(f"/country/all/indicator/{INDICATOR}?date=2015:2025"))
    coverage = validate(allowed, result)
    output = {"indicator": INDICATOR, "source": "World Bank, IMF International Financial Statistics", "source_url": "https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG", "license": "https://creativecommons.org/licenses/by/4.0/", "retrieved_at": datetime.now(timezone.utc).isoformat(), "transformation": "Filtered aggregate regions; indexed by economy and year; null values preserved", "coverage": coverage, "observations": [{"code": c, "economy": allowed[c], "year": y, "value": v} for (c,y),v in sorted(result.items())]}
    path = Path("data/world_bank_inflation_validation.json")
    path.parent.mkdir(exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(output, allow_nan=False), encoding="utf-8")
    tmp.replace(path)
    print(json.dumps({"economies": len(allowed), "coverage": coverage, "US_2023": result["USA",2023], "US_2024": result["USA",2024]}))

if __name__ == "__main__":
    main()
