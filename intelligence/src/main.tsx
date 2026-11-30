import React, {useEffect, useState} from "react";
import {createRoot} from "react-dom/client";
import {Card, Button, HTMLSelect, Tag, Callout, Navbar, H3, H5} from "@blueprintjs/core";
import "@blueprintjs/core/lib/css/blueprint.css";
import "./style.css";
import RelationshipGraph from "./RelationshipGraph";
import {fetchSnapshot} from "./api";
import type {Dataset, MetricRecord, Relationship} from "./types";

import dataset from "./company-data.json";
const bundled:Dataset = dataset as unknown as Dataset;

const money = (value:number) => new Intl.NumberFormat("en-US",{notation:"compact",maximumFractionDigits:2}).format(value);
function Metrics({title,record}:{title:string;record:MetricRecord|null}){
 if(!record || !Object.keys(record.values).length) return <p>{title}: No available records.</p>;
 return <section><H5>{title}</H5><p className="muted">Period: {record.period || "Not specified"} {record.label || ""} · Values in source dataset units</p><table className="bp6-html-table bp6-html-table-striped"><tbody>{Object.entries(record.values).map(([k,v])=><tr key={k}><th>{k.replaceAll("_"," ")}</th><td>{money(v)}</td></tr>)}</tbody></table>{record.source && <a href={record.source} target="_blank" rel="noreferrer">Source filing</a>}</section>;
}
function App(){
 const [snapshot,setSnapshot]=useState<Dataset>(bundled);
 const [mode,setMode]=useState("Bundled snapshot");
 const companies=snapshot.companies;
 useEffect(()=>{
  const base=import.meta.env.VITE_EQUITYLENS_API_URL;
  if(!base) return;
  const controller=new AbortController();
  const timer=setTimeout(()=>controller.abort(),8000);
  fetchSnapshot(base,controller.signal).then(data=>{setSnapshot(data);setMode("API snapshot");setTicker(old=>data.companies.some(c=>c.ticker===old)?old:data.companies[0].ticker);}).catch(()=>{if(!controller.signal.aborted) setMode("Bundled snapshot · API unavailable");}).finally(()=>clearTimeout(timer));
  return ()=>{clearTimeout(timer);controller.abort();};
 },[]);
 const [ticker,setTicker]=useState(companies.some(c=>c.ticker==="AAPL")?"AAPL":companies[0].ticker);
 const [selected,setSelected]=useState<Relationship>("SEC filings");
 const company=companies.find(c=>c.ticker===ticker) ?? companies[0];
 const peers=companies.filter(c=>c.ticker!==ticker && company.industry && c.industry===company.industry);
 const url=company.cik?"https://www.sec.gov/edgar/browse/?CIK="+company.cik:null;
 return <main className="bp6-dark">
 <Navbar><Navbar.Group><Navbar.Heading>EquityLens / Intelligence</Navbar.Heading><Tag minimal>{companies.length} companies</Tag></Navbar.Group></Navbar>
 <section className="workspace">
 <Callout>{mode}. Company records and filing metadata come from EquityLens snapshots. No live Foundry connection.</Callout>
 <label htmlFor="company">Company</label>
 <HTMLSelect id="company" value={ticker} onChange={e=>setTicker(e.target.value)} options={companies.map(c=>({label:c.name+" ("+c.ticker+")",value:c.ticker}))}/>
 <div className="layout"><Card><H3>{company.name}</H3><Tag>{company.ticker}</Tag> <Tag minimal>CIK {company.cik}</Tag>
 <RelationshipGraph company={company} peers={peers} selected={selected} onSelect={setSelected}/>
 <p className="muted">Select a related entity to inspect its source or status. SEC snapshot: {snapshot.generatedAt || "Unknown"}</p></Card>
 <Card><H5>{selected}</H5>{selected==="SEC filings"?<><p>Inspect the original SEC company filing index.</p>{company.latestFiling && <p>Latest recorded filing: {company.latestFiling.form} · {company.latestFiling.date} {company.latestFiling.url && <a href={company.latestFiling.url} target="_blank" rel="noreferrer">View filing</a>}</p>}{url && <a href={url} target="_blank" rel="noreferrer">Open SEC EDGAR filings</a>}<p>SEC status: {company.secStatus}</p></>:(selected==="Industry" || selected==="Peers")?<><p>{company.industry || "Unavailable"} · {company.sector || "Unavailable"}</p><H5>Same-industry companies ({peers.length})</H5><p className="muted">Classification matches, not verified direct competitors.</p><div className="relationships">{peers.map(p=><Button key={p.ticker} small onClick={()=>setTicker(p.ticker)}>{p.ticker}</Button>)}</div></>:selected==="Risk themes"?<>{company.research?<><p>{company.research.businessModel}</p><ul>{company.research.risks.map((risk,i)=><li key={i}>{risk}</li>)}</ul><p className="muted">Existing EquityLens research summaries, not verbatim disclosures.</p>{company.research.source && <a href={company.research.source} target="_blank" rel="noreferrer">Source filing</a>}</>:<p>No curated risk research available.</p>}</>:selected==="Capital structure"?<Metrics title="Capital structure" record={company.capital}/>:<><Metrics title="Annual financials" record={company.annual}/><Metrics title="Latest quarter" record={company.quarterly}/><Metrics title="Capital structure" record={company.capital}/></>}</Card></div>
 <footer>Educational research only. Not investment advice. Built using Palantir's open-source Blueprint UI toolkit; not affiliated with Palantir.</footer></section></main>;
}
const root = document.getElementById("root");
if (!root) throw new Error("Missing application root");
createRoot(root).render(<App/>);

 // Streamlit iframe handshake; standalone Vite mode remains supported.
 if (window.parent !== window) {
   const send = (type:string, payload:Record<string,unknown> = {}) => window.parent.postMessage({isStreamlitMessage:true,type,...payload}, "*");
   const resize = () => send("streamlit:setFrameHeight", {height:Math.ceil(document.documentElement.scrollHeight)});
   window.addEventListener("message", event => {
     if (event.source === window.parent && event.data?.type === "streamlit:render") resize();
   });
   send("streamlit:componentReady",{apiVersion:1});
   new ResizeObserver(resize).observe(root);
   resize();
 }
