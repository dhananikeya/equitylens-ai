"use client";
import {useState} from "react";
import IssuerDirectory from "./IssuerDirectory";
import type {Dataset,MetricRecord} from "./types";
export function Metrics({title,record}:{title:string;record:MetricRecord|null}){
 return <section className="panel"><h2>{title}</h2>{record&&Object.keys(record.values).length?<><p className="note">Period: {record.period || "Unknown"} · Source dataset units</p><dl className="metrics">{Object.entries(record.values).map(([key,value])=><div key={key}><dt>{key.replaceAll("_"," ")}</dt><dd>{new Intl.NumberFormat("en-US",{notation:"compact",maximumFractionDigits:2}).format(value)}</dd></div>)}</dl>{record.source&&<a href={record.source} target="_blank" rel="noreferrer">Source filing ↗</a>}</>:<p className="note">No available records.</p>}</section>
}
export default function Research({data,directory}:{data:Dataset;directory:React.ComponentProps<typeof IssuerDirectory>["data"]}){
 const [query,setQuery]=useState("");
 const [ticker,setTicker]=useState(data.companies.find(c=>c.ticker==="AAPL")?.ticker || data.companies[0]?.ticker);
 const term=query.trim().toLowerCase();
 const matches=data.companies.filter(c=>(c.ticker+" "+c.name).toLowerCase().includes(term));
 const exact=matches.find(c=>c.ticker.toLowerCase()===term)||matches.find(c=>c.name.toLowerCase()===term);
 const c=term?(exact||matches.find(c=>c.ticker===ticker)||matches[0]):data.companies.find(c=>c.ticker===ticker);
 const activeTicker=c?.ticker||"";
 return <main className="page"><p className="eyebrow">COMPANY RESEARCH</p><h1>Company Research Workspace</h1><p className="lede">Find a company by name or ticker. Research results appear directly below.</p><label htmlFor="search">Search company or ticker</label><input id="search" value={query} onChange={e=>setQuery(e.target.value)} placeholder="Apple, MDB, NVIDIA…"/><label htmlFor="company">Select company ({matches.length} matches)</label><select id="company" value={activeTicker} onChange={e=>{setTicker(e.target.value);setQuery("")}}><option value="" disabled>Choose a company</option>{matches.map(x=><option key={x.ticker} value={x.ticker}>{x.ticker} · {x.name}</option>)}</select>{!c&&<p role="status">No matching company in the curated research universe. Search the SEC directory below for additional issuers.</p>}{c&&<><section className="panel"><p className="eyebrow">{c.ticker} · {c.sector}</p><h2>{c.name}</h2><p>{c.industry}</p><p className="note">SEC snapshot: {data.generatedAt || "Unknown"}</p>{c.latestFiling?.url&&<a href={c.latestFiling.url} target="_blank" rel="noreferrer">Latest recorded filing: {c.latestFiling.form} · {c.latestFiling.date} ↗</a>}</section><div className="columns"><Metrics title="Annual financials" record={c.annual}/><Metrics title="Quarterly financials" record={c.quarterly}/></div><Metrics title="Capital structure" record={c.capital}/><section className="panel"><h2>Business and risk research</h2>{c.research?<><p>{c.research.businessModel}</p><ul>{c.research.risks.map((r,i)=><li key={i}>{r}</li>)}</ul>{c.research.source&&<a href={c.research.source} target="_blank" rel="noreferrer">Source filing ↗</a>}</>:<p className="note">No curated research available.</p>}</section></>}<IssuerDirectory data={directory}/></main>
}
