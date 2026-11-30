"use client";
import {useEffect,useState} from "react";
type Filing={reportDate:string;url:string;accessionNumber:string};
type Entry={ticker:string;status:string;filings:Filing[];counts:{groups:number}|null};
const valid=(u:string)=>/^https:\/\/www\.sec\.gov\/Archives\/edgar\/data\/\d+\/\d{18}\/[A-Za-z0-9_.-]+\.html?$/i.test(u);
export default function DisclosureEvidence({ticker,cik}:{ticker:string;cik:string}){
 const [snapshot,setSnapshot]=useState<{retrievedAt:string;rows:Entry[]}|null>(null);
 const [unavailable,setUnavailable]=useState(false);
 const [active,setActive]=useState("issuer");
 useEffect(()=>{const c=new AbortController();fetch("/filing-intelligence.json",{signal:c.signal}).then(r=>{if(!r.ok)throw Error("Unavailable");return r.json()}).then(d=>{if(!Array.isArray(d.rows))throw Error("Invalid snapshot");setSnapshot(d)}).catch(()=>{if(!c.signal.aborted)setUnavailable(true)});return()=>c.abort()},[]);
 const row=snapshot?.rows.find(r=>r.ticker===ticker);
 const filings=(row?.filings??[]).filter(f=>valid(f.url));
 const nodes=[{id:"issuer",label:ticker,kind:"Issuer"},{id:"previous",label:filings[0]?.reportDate??"Not available",kind:"Previous 10-K"},{id:"current",label:filings[1]?.reportDate??"Not available",kind:"Current 10-K"},{id:"comparison",label:row?.status==="extracted"&&row.counts?row.counts.groups+" change groups":"Not available",kind:"Item 1A comparison"}];
 const edges=[["issuer","previous","Filed annual report"],["issuer","current","Filed annual report"],["previous","comparison","Comparison input"],["current","comparison","Comparison input"]];
 const available=(id:string)=>id==="issuer"||id==="previous"&&!!filings[0]||id==="current"&&!!filings[1]||id==="comparison"&&filings.length===2&&row?.status==="extracted"&&!!row.counts;
 const chosen=nodes.find(n=>n.id===active);
 return <section className="panel" aria-labelledby="disclosure-evidence-title"><p className="eyebrow">EVIDENCE GRAPH / PILOT</p><h2 id="disclosure-evidence-title">Disclosure evidence chain</h2><p>Explore relationships derived from original SEC filing metadata and calculated paragraph comparisons. This graph does not infer business relationships or risk severity.</p>
 <div className="columns">{nodes.map(n=><button type="button" className="secondary" key={n.id} aria-pressed={active===n.id} disabled={!available(n.id)} onClick={()=>setActive(n.id)} style={{textAlign:"left",whiteSpace:"normal",overflowWrap:"anywhere",opacity:available(n.id)?1:.55}}><small>{n.kind}</small><br/><strong>{n.label}</strong></button>)}</div>
 <h3>Recorded relationships</h3><ul>{edges.filter(([a,b])=>available(a)&&available(b)).map(([a,b,label])=><li key={a+b}>{nodes.find(n=>n.id===a)?.kind} → {label} → {nodes.find(n=>n.id===b)?.kind}</li>)}</ul>
 <div className="panel" aria-live="polite"><h3>{chosen?.kind}</h3>{!available(active)?<p>No evidence for this selection.</p>:active==="issuer"?<>{/^\d{1,10}$/.test(cik)&&<a href={"https://www.sec.gov/edgar/browse/?CIK="+cik} target="_blank" rel="noreferrer">SEC issuer index ↗</a>}</>:active==="previous"||active==="current"?<a href={filings[active==="previous"?0:1].url} target="_blank" rel="noreferrer">Original SEC filing ↗</a>:<><p>Calculated from the two linked annual disclosures, not an assessment of materiality.</p>{filings.map(f=><p key={f.accessionNumber}><a href={f.url} target="_blank" rel="noreferrer">SEC filing · {f.reportDate} ↗</a></p>)}</>}</div>
 <p className="note">{unavailable?"Snapshot unavailable.":!snapshot?"Loading evidence snapshot…":!row?"No automatic comparison for this issuer. Pilot coverage: Apple, Microsoft and Alphabet.":"Snapshot retrieved: "+snapshot.retrievedAt+". Automated extraction boundaries require independent review."}</p></section>
}
