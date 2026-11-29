"use client";
import {useState} from "react";
type Change={kind:"removed"|"added";text:string};
function normalize(text:string){return text.split(/\n\s*\n/).map(p=>p.replace(/\s+/g," ").trim()).filter(Boolean)}
export default function FilingChanges(){
 const [before,setBefore]=useState(""),[after,setAfter]=useState(""),[oldUrl,setOldUrl]=useState(""),[newUrl,setNewUrl]=useState(""),[result,setResult]=useState<{changes:Change[];same:number;oldUrl:string;newUrl:string}|null>(null);
 const [error,setError]=useState("");
 const safe=(value:string)=>{try{const u=new URL(value);return u.protocol==="https:"&&["www.sec.gov","sec.gov"].includes(u.hostname)&&u.pathname.startsWith("/Archives/")?u.href:""}catch{return ""}};
 function analyze(){
  const a=normalize(before),b=normalize(after);
  if(!a.length||!b.length||a.length>3000||b.length>3000){setError("Enter 1–3,000 nonempty paragraphs in each excerpt.");setResult(null);return}
  if((oldUrl&&!safe(oldUrl))||(newUrl&&!safe(newUrl))){setError("Use original HTTPS SEC Archives links or leave the source blank.");setResult(null);return}
  const remaining=new Map<string,number>();for(const p of b)remaining.set(p,(remaining.get(p)||0)+1);
  const removed:Change[]=[];let same=0;for(const p of a){const n=remaining.get(p)||0;if(n){remaining.set(p,n-1);same++}else removed.push({kind:"removed",text:p})}
  const added:Change[]=[];for(const p of b){const n=remaining.get(p)||0;if(n){added.push({kind:"added",text:p});remaining.set(p,n-1)}}
  setError("");setResult({changes:[...removed,...added],same,oldUrl:safe(oldUrl),newUrl:safe(newUrl)});
 }
 return <section className="panel"><h2>Filing Change Intelligence</h2><p>Compare matching excerpts from two successive filings, such as Risk Factors or Management’s Discussion. Paste the text of the same section, not the entire filing.</p><p className="note">Local, exact normalized paragraph comparison. Paragraph moves are ignored. Revised wording appears as removed and added text. Results do not establish financial materiality. No text is transmitted to a model.</p><div className="columns"><div><label htmlFor="previous-source">Previous SEC filing URL (optional)</label><input id="previous-source" value={oldUrl} onChange={e=>{setOldUrl(e.target.value);setResult(null)}}/><label htmlFor="previous-excerpt">Previous disclosure</label><textarea id="previous-excerpt" maxLength={120000} rows={8} value={before} onChange={e=>{setBefore(e.target.value);setResult(null)}}/></div><div><label htmlFor="current-source">Current SEC filing URL (optional)</label><input id="current-source" value={newUrl} onChange={e=>{setNewUrl(e.target.value);setResult(null)}}/><label htmlFor="current-excerpt">Current disclosure</label><textarea id="current-excerpt" maxLength={120000} rows={8} value={after} onChange={e=>{setAfter(e.target.value);setResult(null)}}/></div></div><button className="primary" onClick={analyze}>Compare disclosures</button>{error&&<p role="alert">{error}</p>}{result&&<div><h3>Comparison results</h3><p role="status">{result.same} matching paragraphs · {result.changes.filter(c=>c.kind==="added").length} added · {result.changes.filter(c=>c.kind==="removed").length} removed</p>{result.oldUrl&&<a href={result.oldUrl} target="_blank" rel="noreferrer">Previous source ↗ </a>}{result.newUrl&&<a href={result.newUrl} target="_blank" rel="noreferrer">Current source ↗</a>}{!result.changes.length&&<p>No paragraph additions or removals detected.</p>}{result.changes.map((c,i)=><div key={i} className={"filing-change "+c.kind}><strong>{c.kind==="added"?"Added wording":"Removed wording"}</strong><p>{c.text}</p></div>)}</div>}</section>
}
