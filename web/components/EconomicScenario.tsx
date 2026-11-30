"use client";
import {useState} from "react";
import {baseline,simulate,type Scenario} from "./scenarioModel";
const fmt=(v:number)=>v.toLocaleString("en-US",{style:"currency",currency:"USD",minimumFractionDigits:2,maximumFractionDigits:2})+"M";
const controls:{key:keyof Scenario;label:string;min:number;max:number;step:number;suffix:string}[]=[
 {key:"growth",label:"Revenue change",min:-40,max:40,step:1,suffix:"%"},
 {key:"inflation",label:"Direct cost change",min:-20,max:40,step:1,suffix:"%"},
 {key:"expenseChange",label:"Operating expense change",min:-20,max:40,step:1,suffix:"%"},
 {key:"rateShock",label:"Borrowing rate shock",min:-5,max:10,step:.25,suffix:" pp"},
 {key:"repricing",label:"Debt repricing exposure",min:0,max:100,step:5,suffix:"%"}
];
export default function EconomicScenario(){
 const [s,S]=useState<Scenario>(baseline);const r=simulate(s);
 return <section className="panel" aria-labelledby="scenario-title"><p className="eyebrow">ECONOMIC INTELLIGENCE / EDUCATIONAL LAB</p><h2 id="scenario-title">Economic Scenario Lab</h2><p>Explore a fictional business with annual revenue of $100M, direct costs of $55M, operating expenses of $25M and debt of $40M at 5% interest. These are illustrative assumptions, not company data.</p>
 <div className="columns"><div>{controls.map(c=><div key={c.key}><label htmlFor={"scenario-"+c.key}>{c.label}: {s[c.key]}{c.suffix}</label><input id={"scenario-"+c.key} type="range" min={c.min} max={c.max} step={c.step} value={s[c.key]} onChange={e=>S(p=>({...p,[c.key]:Number(e.target.value)}))}/></div>)}<button className="secondary" onClick={()=>S(baseline)}>Reset scenario</button></div><div aria-live="polite"><h3>Modeled annual results</h3><dl className="metrics">{[["Baseline pre-tax earnings",r.base],["Scenario pre-tax earnings",r.pretax],["Change in pre-tax earnings",r.delta],["Scenario revenue",r.revenue],["Direct costs",r.cost],["Operating expenses",r.opex],["Operating income",r.operating],["Interest expense",r.interest]].map(([label,value])=><div key={label}><dt>{label}</dt><dd data-testid={label==="Scenario pre-tax earnings"?"scenario-pretax":undefined}>{fmt(Number(value))}</dd></div>)}</dl><p>Operating margin: {r.margin===null?"N/A":r.margin.toFixed(2)+"%"}</p></div></div>
 <p className="note">Independent one-period sensitivity assumptions. Direct cost change is not a forecast from CPI. Debt exposure reprices immediately for the modeled year; other debt retains its original rate. No volume/cost linkage, taxes, refinancing fees, other income, or cash-flow forecasts. Not investment advice.</p><a href="/market/">Explore reported economic indicators ↗</a></section>
}
