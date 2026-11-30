"""Bounded SEC retrieval for the 10-K extraction research prototype."""
import json
import re
import time
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.parse import urlsplit
from backend.filing_extraction import extract_risk_factors

MAX_BYTES=20_000_000
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def filing_url(cik, accession, document):
    if not re.fullmatch(r"[0-9]{1,10}",str(cik)) or int(cik)==0:
        raise ValueError("Invalid CIK")
    if not re.fullmatch(r"\d{10}-\d{2}-\d{6}",accession):
        raise ValueError("Invalid accession")
    if not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]{0,180}\.html?",document,re.I) or ".." in document:
        raise ValueError("Invalid primary HTML document")
    return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession.replace('-','')}/{document}"

class SECClient:
    def __init__(self, agent):
        if "@" not in agent or "\n" in agent or "\r" in agent:
            raise ValueError("Descriptive application and contact email required")
        self.agent=agent
        self.opener=build_opener(NoRedirect())
        self.last=0.0
    def get(self,url):
        u=urlsplit(url)
        if u.scheme!="https" or u.netloc not in {"www.sec.gov","data.sec.gov"} or u.query or u.fragment:
            raise ValueError("Only approved SEC HTTPS endpoints")
        if not (re.fullmatch(r"/submissions/CIK\d{10}\.json",u.path) and u.netloc=="data.sec.gov" or re.fullmatch(r"/Archives/edgar/data/\d{1,10}/\d{18}/[A-Za-z0-9_.-]+\.html?",u.path,re.I) and u.netloc=="www.sec.gov"):
            raise ValueError("Unsupported SEC endpoint")
        time.sleep(max(0,0.6-(time.monotonic()-self.last)))
        self.last=time.monotonic()
        with self.opener.open(Request(url,headers={"User-Agent":self.agent,"Accept-Encoding":"identity"}),timeout=30) as r:
            data=r.read(MAX_BYTES+1)
        if len(data)>MAX_BYTES:
            raise ValueError("SEC document exceeds size limit")
        return data
    def recent_annuals(self,cik):
        if not re.fullmatch(r"\d{1,10}",str(cik)) or int(cik)==0:
            raise ValueError("Invalid CIK")
        cik=str(cik).zfill(10)
        data=json.loads(self.get(f"https://data.sec.gov/submissions/CIK{cik}.json"))
        recent=data["filings"]["recent"]
        rows=[]
        for i,form in enumerate(recent["form"]):
            if form!="10-K":
                continue
            row={k:recent[k][i] for k in ("accessionNumber","primaryDocument","filingDate","reportDate")}
            if not row["reportDate"] or row["reportDate"] in {x["reportDate"] for x in rows}:
                continue
            row["url"]=filing_url(cik,row["accessionNumber"],row["primaryDocument"])
            rows.append(row)
            if len(rows)==2:
                break
        return sorted(rows,key=lambda r:r["reportDate"])
    def extract(self, row):
        raw=self.get(row["url"])
        result=extract_risk_factors(raw.decode("utf-8",errors="replace"))
        return {**row,**result}
