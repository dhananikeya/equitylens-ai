"use client";
import {useState} from "react";
type Issuer={ticker:string;name:string;cik:string;exchange:string;covered:boolean};
export default function IssuerDirectory({data}:{data:{retrievedAt:string|null;rows:Issuer[]}}){
 const [query,setQuery]=useState("");
 const q=query.trim().toLowerCase();
 const matches=q?data.rows.filter(r=>(r.ticker+" "+r.name+" "+r.cik).toLowerCase().includes(q)):[];
 return <section className="panel"><h2>Expanded SEC issuer discovery</h2><p className="note">Directory records are not necessarily active common stocks or complete financial profiles. Retrieved: {data.retrievedAt||"Not yet available"}.</p>{!data.rows.length?<p>Directory refresh has not yet succeeded. Existing company research remains available.</p>:<><label htmlFor="issuer-search">Search the SEC directory</label><input id="issuer-search" value={query} onChange={e=>setQuery(e.target.value)} placeholder="Ticker, issuer name or CIK"/><p role="status">{q?matches.length+" matching directory records":"Enter a search to explore "+data.rows.length.toLocaleString()+" directory records."}</p><div className="peer-table-scroll">{q&&<table className="peer-table"><thead><tr>{["Ticker","Issuer","Exchange","Coverage","SEC"].map(h=><th key={h}>{h}</th>)}</tr></thead><tbody>{matches.slice(0,50).map(r=><tr key={r.ticker+":"+r.cik+":"+r.exchange}><th>{r.ticker}</th><td>{r.name}</td><td>{r.exchange||"Not specified"}</td><td>{r.covered?"Ticker in research universe":"Directory only"}</td><td><a href={"https://www.sec.gov/edgar/browse/?CIK="+encodeURIComponent(r.cik)} target="_blank" rel="noreferrer">SEC filings ↗</a></td></tr>)}</tbody></table>}</div>{matches.length>50&&<p>Showing 50 matches; refine your search.</p>}</>}</section>
}
