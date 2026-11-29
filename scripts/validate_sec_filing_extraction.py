"""Small real-filing smoke test; print metadata only, not filing text."""
import os
from backend.sec_filing_client import SECClient
from backend.filing_changes import compare
def main():
    client=SECClient(os.environ["SEC_USER_AGENT"])
    successes=0
    for cik in ("320193","789019","1652044"):
        rows=client.recent_annuals(cik)
        if len(rows)!=2:
            print(cik,"review required: insufficient comparable filings")
            continue
        results=[client.extract(row) for row in rows]
        for result in results:
            print(cik,result["reportDate"],result["url"],result["status"],len(result.get("text") or ""))
        if all(r["status"]=="extracted" for r in results):
            comparison=compare(results[0]["text"],results[1]["text"])
            print(cik,"comparison groups",len(comparison["changes"]))
            successes+=1
    print("Comparable issuer pairs:",successes,"of 3")
    if not successes:
        raise RuntimeError("No comparable real-filing pair extracted")
if __name__=="__main__":
    main()
