import React, {useState} from "react";
import {createRoot} from "react-dom/client";
import {Card, Button, HTMLSelect, Tag, Callout, Navbar, H3, H5} from "@blueprintjs/core";
import "@blueprintjs/core/lib/css/blueprint.css";
import "./style.css";

const companies = [
 {name:"Apple Inc.", ticker:"AAPL", cik:"0000320193", industry:"Consumer electronics"},
 {name:"Microsoft Corporation", ticker:"MSFT", cik:"0000789019", industry:"Enterprise software"},
 {name:"NVIDIA Corporation", ticker:"NVDA", cik:"0001045810", industry:"Semiconductors"}
];
const types = ["SEC filings","Financial metrics","Industry"];
function App(){
 const [ticker,setTicker]=useState("AAPL");
 const [selected,setSelected]=useState("SEC filings");
 const company=companies.find(c=>c.ticker===ticker);
 const url="https://www.sec.gov/edgar/browse/?CIK="+company.cik;
 return <main className="bp6-dark">
 <Navbar><Navbar.Group><Navbar.Heading>EquityLens / Intelligence</Navbar.Heading><Tag minimal>Local prototype</Tag></Navbar.Group></Navbar>
 <section className="workspace">
 <Callout>Standalone Blueprint prototype. Company records are a static seed dataset; no live Foundry connection or financial metrics are available yet.</Callout>
 <label htmlFor="company">Company</label>
 <HTMLSelect id="company" value={ticker} onChange={e=>setTicker(e.target.value)} options={companies.map(c=>({label:c.name+" ("+c.ticker+")",value:c.ticker}))}/>
 <div className="layout"><Card><H3>{company.name}</H3><Tag>{company.ticker}</Tag> <Tag minimal>CIK {company.cik}</Tag>
 <div className="relationships">{types.map(type=><Button key={type} active={type===selected} onClick={()=>setSelected(type)}>{type}</Button>)}</div>
 <p className="muted">Select a related entity to inspect its source or status.</p></Card>
 <Card><H5>{selected}</H5>{selected==="SEC filings"?<><p>Inspect the original SEC company filing index.</p><a href={url} target="_blank" rel="noreferrer">Open SEC EDGAR filings</a></>:selected==="Industry"?<p>{company.industry} (prototype classification)</p>:<p>Not loaded. Financial values will be connected to the existing EquityLens SEC pipeline in the next phase.</p>}</Card></div>
 <footer>Educational research only. Not investment advice. Built using Palantir's open-source Blueprint UI toolkit; not affiliated with Palantir.</footer></section></main>;
}
createRoot(document.getElementById("root")).render(<App/>);
