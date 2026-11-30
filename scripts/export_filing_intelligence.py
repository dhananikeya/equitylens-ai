"""Generate bounded static comparison metadata; no issuer text is redistributed."""
import json, os
from pathlib import Path
from datetime import datetime, timezone
from backend.sec_filing_client import SECClient
from backend.filing_changes import compare

def main():
    client=SECClient(os.environ["SEC_USER_AGENT"])
    rows=[]
    for ticker,name,cik in (("AAPL","Apple","320193"),("MSFT","Microsoft","789019"),("GOOGL","Alphabet","1652044")):
        entry={"ticker":ticker,"company":name,"status":"review_required","filings":[],"counts":None}
        filings=client.recent_annuals(cik)
        entry["filings"]=[{k:r[k] for k in ("reportDate","filingDate","url","accessionNumber")} for r in filings]
        if len(filings)==2:
            results=[client.extract(row) for row in filings]
            if all(r["status"]=="extracted" for r in results):
                result=compare(results[0]["text"],results[1]["text"])
                entry["counts"]={"groups":len(result["changes"]),"unchanged":result["unchangedParagraphs"],"previous":result["previousParagraphs"],"current":result["currentParagraphs"],"insert":sum(c["type"]=="insert" for c in result["changes"]),"delete":sum(c["type"]=="delete" for c in result["changes"]),"replace":sum(c["type"]=="replace" for c in result["changes"])}
                entry["status"]="extracted"
        rows.append(entry)
    target=Path("web/public/filing-intelligence.json")
    tmp=target.with_suffix(".tmp")
    tmp.write_text(json.dumps({"retrievedAt":datetime.now(timezone.utc).isoformat(),"rows":rows},allow_nan=False),encoding="utf-8")
    tmp.replace(target)
    print("Generated comparison metadata for",sum(r["status"]=="extracted" for r in rows),"of",len(rows),"companies")
if __name__=="__main__":
    main()
