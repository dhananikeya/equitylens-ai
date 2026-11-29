import React from "react";
import type {Company, Relationship} from "./types";
interface Props {company:Company; peers:Company[]; selected:Relationship; onSelect:(value:Relationship)=>void}

export default function RelationshipGraph({company, peers, selected, onSelect}:Props) {
 const nodes: {key:Relationship;label:string;detail:string;pos:string;tone:string}[] = [
  {key:"SEC filings", label:"SEC filings", detail:company.latestFiling?.form || "No filing record", pos:"top", tone:"blue"},
  {key:"Industry", label:"Industry", detail:company.industry || "Not classified", pos:"left", tone:"teal"},
  {key:"Financial metrics", label:"Financials", detail:company.annual || company.quarterly ? "Financial records" : "No records", pos:"right", tone:"blue"},
  {key:"Peers", label:"Industry peers", detail:peers.length+" related companies", pos:"lower-left", tone:"teal"},
  {key:"Risk themes", label:"Risk themes", detail:company.research?.risks?.length ? company.research.risks.length+" research themes" : "No themes", pos:"lower-right", tone:"amber"},
  {key:"Capital structure", label:"Capital structure", detail:company.capital ? "Debt and cash" : "No records", pos:"bottom", tone:"blue"}
 ];
 return <section className="graph-section" aria-label="Company relationship explorer">
  <div className="graph-heading"><span>RELATIONSHIP EXPLORER</span><span>6 relationship types</span></div>
  <div className="graph-canvas">
   <svg className="graph-edges" viewBox="0 0 600 480" preserveAspectRatio="none" aria-hidden="true">
    {[[300,59],[105,151],[495,151],[105,329],[495,329],[300,421]].map(([x,y],i)=><line key={i} x1="300" y1="240" x2={x} y2={y} className={selected===nodes[i].key?"edge-active":""}/>)}
   </svg>
   <div className="graph-center"><span className="graph-kicker">COMPANY</span><strong>{company.ticker}</strong><span className="graph-company-name" title={company.name}>{company.name}</span></div>
   {nodes.map(n=><button type="button" key={n.key} className={"graph-node graph-"+n.pos+" tone-"+n.tone+(selected===n.key?" is-selected":"")} aria-pressed={selected===n.key} onClick={()=>onSelect(n.key)} title={n.detail}><span className="node-dot"/><span className="node-label">{n.label}</span><span className="node-detail">{n.detail}</span></button>)}
  </div>
  <div className="graph-legend"><span><i className="legend-blue"/>Evidence &amp; financials</span><span><i className="legend-teal"/>Classification</span><span><i className="legend-amber"/>Risk research</span></div>
 </section>;
}
