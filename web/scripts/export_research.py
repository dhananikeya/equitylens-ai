"""Export the existing filing archive and learning content without importing Streamlit."""
import ast,json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"web/generated"
def safe_url(value):
    try:
        p=urlparse(value or "")
        return value if p.scheme=="https" and p.hostname in {"sec.gov","www.sec.gov"} else ""
    except ValueError:
        return ""
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    summary=json.loads((ROOT/"data/sec_summary.json").read_text())
    archive=json.loads((ROOT/"data/sec_filings.json").read_text())
    rows=[]
    seen=set()
    for key,feed in archive.items():
        if not isinstance(feed,dict): continue
        for f in feed.get("filings",[]):
            row={"company":feed.get("entity_name") or key.split(" (")[0],"ticker":feed.get("ticker") or "","form":f.get("form") or "","filed":f.get("filing_date") or "","accepted":f.get("acceptance_datetime") or "","period":f.get("report_date") or "","description":f.get("description") or f.get("primary_document") or "","items":f.get("items") or "","firstSeen":f.get("first_seen_utc") or "","accession":f.get("accession_number") or "","url":safe_url(f.get("url"))}
            identity=(row["ticker"],row["accession"] or row["url"] or (row["form"],row["filed"],row["description"]))
            if identity not in seen:
                seen.add(identity);rows.append(row)
    rows.sort(key=lambda r:(r["filed"],r["accepted"]),reverse=True)
    (OUT/"filings.json").write_text(json.dumps({"generatedAt":summary.get("generated_at_utc"),"rows":rows},ensure_ascii=False))
    tree=ast.parse((ROOT/"views/learn.py").read_text())
    wanted={"learning_items","path_terms","path_descriptions","path_steps","video_resources"}
    values={}
    for node in ast.walk(tree):
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in wanted:
            values[node.targets[0].id]=ast.literal_eval(node.value)
    if set(values)!=wanted: raise ValueError("Missing learning content")
    values["path_terms"]={k:sorted(v) if v is not None else None for k,v in values["path_terms"].items()}
    (OUT/"learn.json").write_text(json.dumps(values,ensure_ascii=False))
if __name__=="__main__":main()
