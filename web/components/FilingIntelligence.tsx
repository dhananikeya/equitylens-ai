"use client";
import {useEffect,useState} from "react";
type Filing={reportDate:string;filingDate:string;url:string;accessionNumber:string};
type Counts={groups:number;unchanged:number;previous:number;current:number;insert:number;delete:number;replace:number};
type Entry={ticker:string;company:string;status:string;filings:Filing[];counts:Counts|null};
type Snapshot={retrievedAt:string;rows:Entry[]};
const safe=(url:string)=>/^https:\/\/www\.sec\.gov\/Archives\/edgar\/data\/\d+\/\d{18}\/[A-Za-z0-9_.-]+\.html?$/i.test(url);
export default function FilingIntelligence(){
 const [data,D]=useState<Snapshot|null>(null),[ticker,T]=useState("AAPL"),[status,S]=useState("Loading comparison snapshot…");
 useEffect(()=>{const c=new AbortController();fetch("/filing-intelligence.json",{signal:c.signal}).then(r=>{if(!r.ok)throw Error("Unavailable");return r.json()}).then(d=>{if(!Array.isArray(d.rows)||!d.rows.length)throw Error("Empty");D(d);T(d.rows[0].ticker);S("")}).catch(()=>{if(!c.signal.aborted)S("Automated comparison snapshot unavailable. Manual comparison remains available below.")});return ()=>c.abort()},[]);
 const entry=data?.rows.find(r=>r.ticker===ticker);
 return <section className="panel" aria-labelledby="auto-filing-title"><p className="eyebrow">SEC INTELLIGENCE / PILOT</p><h2 id="auto-filing-title">Automatic filing comparison</h2><p>Compare 10-K Item 1A Risk Factors across two annual reporting periods. This pilot displays calculated metadata only; original wording is available in the linked SEC disclosures.</p>
 {status&&<p role="status">{status}</p>}
 {data&&<><p className="note">Snapshot retrieved: {data.retrievedAt}. Not a live feed. Coverage limited to pilot issuers.</p><label htmlFor="auto-filing-company">Company</label><select id="auto-filing-company" value={ticker} onChange={e=>T(e.target.value)}>{data.rows.map(r=><option key={r.ticker} value={r.ticker}>{r.company} ({r.ticker})</option>)}</select></>}
 {entry&&<><div className="columns">{entry.filings.map((f,i)=><section className="panel" key={f.accessionNumber}><p className="eyebrow">{i===0?"PREVIOUS":"CURRENT"} PERIOD</p><h3>{f.reportDate}</h3><p>Filed: {f.filingDate}</p>{safe(f.url)&&<a href={f.url} target="_blank" rel="noreferrer">Original SEC filing ↗</a>}</section>)}</div>
 {entry.status==="extracted"&&entry.counts?<><div className="stats"><div><span>Text-change groups</span><strong>{entry.counts.groups}</strong></div><div><span>Matching paragraphs</span><strong>{entry.counts.unchanged}</strong></div><div><span>Current paragraphs</span><strong>{entry.counts.current}</strong></div></div><p>Insertion groups: {entry.counts.insert} · Deletion groups: {entry.counts.delete} · Replacement groups: {entry.counts.replace}</p></>:<p role="status">Review required: a unique comparable section could not be extracted.</p>}</>}
 <p className="note">Exact normalized paragraph sequence comparison; moves and formatting can affect counts. Not a materiality assessment or investment recommendation. Extraction boundaries have not been independently reviewed. For exact wording use the original sources or manual comparison below.</p></section>
}
