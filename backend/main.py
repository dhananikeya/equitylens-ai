"""Read-only public financial research API. No API keys or external hosting required."""
from contextlib import closing
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import os
from backend.database import connect, company

app = FastAPI(title="EquityLens Research API",version="0.1.0",description="Repository-backed research snapshots; educational use only.")

app.add_middleware(CORSMiddleware, allow_origins=[s.strip() for s in os.getenv("EQUITYLENS_ORIGINS","http://localhost:5173,http://127.0.0.1:5173").split(",") if s.strip()], allow_methods=["GET"], allow_headers=["Accept"])

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/api/companies")
def companies(search:str="",limit:int=Query(50,ge=1,le=200),offset:int=Query(0,ge=0)):
    with closing(connect()) as db:
        rows=db.execute("SELECT ticker,name,sector,industry FROM companies WHERE contains(lower(ticker || ' ' || name),lower(?)) ORDER BY ticker LIMIT ? OFFSET ?",[search,limit,offset]).fetchall()
    return [{"ticker":t,"name":n,"sector":s,"industry":i} for t,n,s,i in rows]

@app.get("/api/companies/{ticker}")
def detail(ticker:str):
    with closing(connect()) as db:
        record=company(db,ticker)
    if record is None:
        raise HTTPException(404,"Company not found")
    return record

@app.get("/api/companies/{ticker}/peers")
def peers(ticker:str):
    with closing(connect()) as db:
        record=company(db,ticker)
        if record is None:
            raise HTTPException(404,"Company not found")
        rows=db.execute("SELECT ticker,name FROM companies WHERE industry=? AND industry<>'' AND ticker<>? ORDER BY ticker",[record["industry"],record["ticker"]]).fetchall()
    return {"relationship":"same industry classification, not verified competitors","companies":[{"ticker":t,"name":n} for t,n in rows]}

@app.get("/api/snapshot")
def snapshot():
    with closing(connect()) as db:
        rows=db.execute("SELECT payload FROM companies ORDER BY ticker").fetchall()
    import json
    from backend.database import SNAPSHOT
    generated=json.loads(SNAPSHOT.read_text(encoding="utf-8")).get("generatedAt")
    return {"generatedAt":generated,"companies":[json.loads(row[0]) for row in rows]}

@app.get("/api/companies/{ticker}/metrics")
def metrics(ticker:str):
    with closing(connect()) as db:
        if company(db,ticker) is None:
            raise HTTPException(404,"Company not found")
        rows=db.execute("SELECT category,period,metric,value,source FROM metrics WHERE ticker=? ORDER BY category,metric",[ticker.upper()]).fetchall()
    return [{"category":c,"period":p,"metric":m,"value":v,"source":s} for c,p,m,v,s in rows]
