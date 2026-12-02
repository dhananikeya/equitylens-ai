import requests
import streamlit as st


SEC_REQUEST_HEADERS = {
    "User-Agent": "EquityLens AI research app dhananikeya@gmail.com",
    "From": "dhananikeya@gmail.com",
    "Accept": "application/json",
}

# Backwards-compatible alias for the existing company-facts helper.
HEADERS = SEC_REQUEST_HEADERS


@st.cache_data(ttl=3600)
def get_company_facts(cik):
    cik = str(cik).zfill(10)
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"

    response = requests.get(
        url,
        headers=SEC_REQUEST_HEADERS,
        timeout=20,
    )
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=86400)
def get_sec_ticker_directory():
    response = requests.get(
        "https://www.sec.gov/files/company_tickers.json",
        headers=SEC_REQUEST_HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()

    directory = {}
    for row in payload.values():
        ticker = str(row.get("ticker", "")).upper().strip()
        if ticker:
            directory[ticker] = {
                "cik": str(row.get("cik_str", "")).zfill(10),
                "title": row.get("title", ""),
            }
    return directory


def sec_filing_url(cik, accession, primary_document):
    if not cik or not accession or not primary_document:
        return ""
    return (
        "https://www.sec.gov/Archives/edgar/data/"
        + str(int(cik))
        + "/"
        + str(accession).replace("-", "")
        + "/"
        + str(primary_document)
    )


def sec_rows_from_recent(recent, cik):
    forms = recent.get("form", []) if isinstance(recent, dict) else []
    rows = []

    def value(field, index, default=""):
        values = recent.get(field, []) if isinstance(recent, dict) else []
        return values[index] if index < len(values) else default

    for index, form in enumerate(forms):
        accession = value("accessionNumber", index)
        primary_document = value("primaryDocument", index)
        rows.append({
            "form": form,
            "filing_date": value("filingDate", index),
            "report_date": value("reportDate", index),
            "accession_number": accession,
            "primary_document": primary_document,
            "description": value("primaryDocDescription", index),
            "items": value("items", index),
            "url": sec_filing_url(cik, accession, primary_document),
        })

    return rows


@st.cache_data(ttl=900)
def get_sec_company_research(ticker):
    ticker = str(ticker).upper().strip()
    directory = get_sec_ticker_directory()
    ticker_record = directory.get(ticker)

    if not ticker_record:
        return {
            "ticker": ticker,
            "cik": "",
            "entity_name": "",
            "filings": [],
            "registration_filings": [],
            "sec_company_url": "",
            "status": "Ticker not resolved in SEC directory",
        }

    cik = ticker_record["cik"]
    response = requests.get(
        f"https://data.sec.gov/submissions/CIK{cik}.json",
        headers=SEC_REQUEST_HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    submissions = response.json()

    recent = submissions.get("filings", {}).get("recent", {})
    recent_rows = sec_rows_from_recent(recent, cik)

    registration_forms = {
        "S-1", "S-1/A",
        "F-1", "F-1/A",
        "S-11", "S-11/A",
    }
    registration_rows = [
        row for row in recent_rows
        if row.get("form") in registration_forms
    ]

    if not registration_rows:
        history_files = submissions.get("filings", {}).get("files", []) or []
        for history_file in history_files:
            history_name = history_file.get("name")
            if not history_name:
                continue
            history_response = requests.get(
                "https://data.sec.gov/submissions/" + history_name,
                headers=SEC_REQUEST_HEADERS,
                timeout=30,
            )
            history_response.raise_for_status()
            historical_rows = sec_rows_from_recent(
                history_response.json(),
                cik,
            )
            registration_rows.extend(
                row for row in historical_rows
                if row.get("form") in registration_forms
            )
            if registration_rows:
                break

    seen_accessions = set()
    registration_unique = []
    for row in registration_rows:
        accession = row.get("accession_number")
        if accession and accession in seen_accessions:
            continue
        if accession:
            seen_accessions.add(accession)
        registration_unique.append(row)

    return {
        "ticker": ticker,
        "cik": cik,
        "entity_name": submissions.get(
            "name",
            ticker_record.get("title", ""),
        ),
        "filings": recent_rows[:200],
        "registration_filings": registration_unique,
        "sec_company_url": (
            "https://www.sec.gov/edgar/browse/"
            + f"?CIK={int(cik)}&owner=exclude&action=getcompany"
        ),
        "status": "available",
    }


def latest_filing_by_forms(filings, forms):
    wanted_forms = set(forms)
    for filing in filings:
        if filing.get("form") in wanted_forms:
            return filing
    return {}


@st.cache_data(ttl=86400, max_entries=40)
def get_annual_disclosure_sections(url):
    """Conservative heading-based extraction from original SEC annual HTML."""
    import re
    from urllib.parse import urlsplit
    from bs4 import BeautifulSoup
    parts = urlsplit(str(url))
    if parts.scheme != "https" or parts.hostname != "www.sec.gov" or not parts.path.startswith("/Archives/edgar/data/"):
        raise ValueError("Expected an original SEC archive filing URL.")
    response = requests.get(url, headers={**SEC_REQUEST_HEADERS, "Accept": "text/html"}, timeout=20, allow_redirects=False)
    response.raise_for_status()
    if response.status_code != 200 or len(response.content) > 30_000_000:
        raise ValueError("Filing unavailable or too large for this comparison.")
    soup = BeautifulSoup(response.content, "html.parser")
    for tag in soup.find_all(["script", "style", "table", "ix:hidden", "ix:header"]):
        tag.decompose()
    lines = [" ".join(line.split()) for line in soup.get_text("\n").splitlines() if line.strip()]
    headings = []
    for i, line in enumerate(lines):
        if len(line) > 180:
            continue
        candidate = line
        if i+1 < len(lines) and len(line) < 25:
            candidate += " " + lines[i+1]
        match = re.match(r"^item\s+(1a|1b|1c|1|2|3|4|5|6|7a|7|8)\s*[.\-–:]?\s*(.*)", candidate, re.I)
        if match:
            headings.append((i, match.group(1).lower(), match.group(2).lower()))
    output = {}
    for name, item, title in [
        ("Risk factors", "1a", "risk factors"),
        ("Management discussion", "7", "management"),
    ]:
        candidates = []
        for n, (start, code, heading) in enumerate(headings):
            if code != item or title not in heading:
                continue
            end = headings[n+1][0] if n+1 < len(headings) else start
            body = lines[start+1:end]
            if sum(len(x) for x in body) >= 1000 and sum(len(x) for x in body) <= 500_000:
                candidates.append(body)
        if candidates:
            output[name] = max(candidates, key=lambda body: sum(len(x) for x in body))
    return output


def compare_disclosure_sections(previous, current, max_examples=5):
    """Exact normalized paragraph comparison, not semantic risk classification."""
    def paragraphs(lines):
        result = {}
        for line in lines:
            normalized = " ".join(line.lower().split())
            if len(normalized) >= 120:
                result.setdefault(normalized, line)
        return result
    old, new = paragraphs(previous), paragraphs(current)
    if not old or not new:
        return None
    added = [new[k] for k in new if k not in old]
    removed = [old[k] for k in old if k not in new]
    return {"added_count": len(added), "removed_count": len(removed),
            "added": added[:max_examples], "removed": removed[:max_examples]}


def extract_revenue_breakdowns(document, report_date):
    """Find single-axis, same-period revenue groups reconciled to consolidated revenue."""
    from bs4 import BeautifulSoup
    from datetime import date
    from decimal import Decimal, InvalidOperation
    import re

    soup = BeautifulSoup(document, "html.parser")
    def local(tag):
        return (tag.name or "").split(":")[-1]
    def first_text(tag, name):
        node = tag.find(lambda t: local(t) == name)
        return node.get_text(strip=True) if node else ""
    def suffix(value):
        return str(value or "").split(":")[-1].lower()
    contexts, units = {}, {}
    for tag in soup.find_all(lambda t: local(t) in {"context", "unit"}):
        identifier = tag.get("id")
        if not identifier:
            continue
        if local(tag) == "unit":
            measures = tag.find_all(lambda t: local(t) == "measure")
            if len(measures) == 1 and not tag.find(lambda t: local(t) == "divide"):
                currency = measures[0].get_text(strip=True)
                if currency.lower().startswith("iso4217:"):
                    units[identifier] = currency.split(":")[-1].upper()
            continue
        start, end = first_text(tag, "startdate"), first_text(tag, "enddate")
        try:
            if end != report_date or not 350 <= (date.fromisoformat(end)-date.fromisoformat(start)).days <= 380:
                continue
        except ValueError:
            continue
        members = tag.find_all(lambda t: local(t) in {"explicitmember", "typedmember"})
        if not members:
            contexts[identifier] = (start, end, "", "")
        elif len(members) == 1 and local(members[0]) == "explicitmember":
            contexts[identifier] = (start, end, members[0].get("dimension", ""), members[0].get_text(strip=True))
    concepts = {"revenuefromcontractwithcustomerexcludingassessedtax", "revenues", "salesrevenuenet", "revenuefromcontractwithcustomerincludingassessedtax"}
    axes = {"statementbusinesssegmentsaxis": "Business segments", "productorserviceaxis": "Products and services", "geographicalaxis": "Geographic markets"}
    totals, groups = {}, {}
    for fact in soup.find_all(lambda t: local(t) == "nonfraction"):
        concept = fact.get("name", "")
        if suffix(concept) not in concepts or not concept.lower().startswith("us-gaap:"):
            continue
        context = contexts.get(fact.get("contextref"))
        currency = units.get(fact.get("unitref"))
        if not context or not currency or fact.get("xsi:nil") == "true":
            continue
        raw = fact.get_text(strip=True).replace(",", "").replace(" ", "").replace("\u00a0", "")
        fmt = suffix(fact.get("format"))
        if fmt and fmt not in {"num-dot-decimal", "numdotdecimal", "num-dot-decimal-in", "numdotdecimalin"}:
            continue
        if not re.fullmatch(r"\d+(?:\.\d+)?", raw) or fact.get("sign") == "-":
            continue
        try:
            scale = int(fact.get("scale", "0"))
            if not -9 <= scale <= 12:
                continue
            amount = Decimal(raw) * Decimal(10)**scale
        except (InvalidOperation, ValueError):
            continue
        start, end, axis, member = context
        base = (concept.lower(), currency, start, end)
        if not axis:
            totals.setdefault(base, set()).add(amount)
        elif suffix(axis) in axes and member:
            groups.setdefault((base, axis), {}).setdefault(member, set()).add(amount)
    result = []
    for (base, axis), members in groups.items():
        total_values = totals.get(base, set())
        if len(total_values) != 1 or len(members) < 2 or any(len(v) != 1 for v in members.values()):
            continue
        total = next(iter(total_values))
        if total <= 0:
            continue
        rows = [(member, next(iter(values))) for member, values in members.items()]
        subtotal = sum(amount for _, amount in rows)
        if abs(subtotal-total) > total*Decimal("0.005"):
            continue
        result.append({"category": axes[suffix(axis)], "axis": axis, "concept": base[0],
                       "currency": base[1], "period_start": base[2], "period_end": base[3],
                       "total": float(total), "subtotal": float(subtotal),
                       "members": [{"member": member, "revenue": float(amount)}
                                   for member, amount in sorted(rows, key=lambda row: row[1], reverse=True)]})
    return result


@st.cache_data(ttl=86400, max_entries=40)
def get_revenue_breakdowns(url, report_date):
    from urllib.parse import urlsplit
    parts = urlsplit(str(url))
    if parts.scheme != "https" or parts.hostname != "www.sec.gov" or not parts.path.startswith("/Archives/edgar/data/"):
        raise ValueError("Expected an original SEC filing.")
    response = requests.get(url, headers={**SEC_REQUEST_HEADERS, "Accept": "text/html"}, timeout=20, allow_redirects=False)
    response.raise_for_status()
    if response.status_code != 200 or len(response.content) > 30_000_000:
        raise ValueError("Filing unavailable or too large.")
    return extract_revenue_breakdowns(response.content, report_date)
