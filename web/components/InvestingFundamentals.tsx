"use client";
import {useState} from "react";
const money=(n:number)=>n.toLocaleString("en-US",{style:"currency",currency:"USD",maximumFractionDigits:0});
export default function InvestingFundamentals(){
 const [weight,W]=useState(50),[shock,S]=useState(30),[years,Y]=useState(20),[gross,G]=useState(7),[feeA,A]=useState(.1),[feeB,B]=useState(1);
 const loss=weight*shock/100;
 const value=(fee:number)=>10000*Math.pow((1+gross/100)*(1-fee/100),years);
 return <section className="panel" aria-labelledby="investing-fundamentals" style={{borderColor:"#39766f"}}>
 <p className="eyebrow">INVESTMENT LITERACY</p><h2 id="investing-fundamentals">Investing fundamentals</h2>
 <p>Understanding a business is different from deciding whether an investment suits a person's financial circumstances. Research does not guarantee returns.</p>
 <div className="columns">
 <div><h3>Diversification and concentration</h3><p>Spreading exposure among assets can reduce dependence on a single issuer. Shared economic risks remain, and diversified portfolios can lose money.</p><a href="https://www.investor.gov/additional-resources/general-resources/publications-research/info-sheets/beginners-guide-asset" target="_blank" rel="noreferrer">SEC investor education: diversification ↗</a></div>
 <div><h3>Funds and indexes</h3><p>Mutual funds and ETFs pool investments. An index strategy seeks to track a benchmark; not every ETF is an index fund or broadly diversified. Review holdings, expenses and risks in the prospectus.</p><a href="https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/characteristics-mutual-funds-exchange-traded-funds" target="_blank" rel="noreferrer">SEC investor education: funds ↗</a></div>
 </div>
 <div className="columns"><section className="panel"><h3>Concentration Risk Lab</h3><p>Hypothetical starting value: $10,000.</p>
 <label htmlFor="risk-weight">Exposure to one company: {weight}%</label><input id="risk-weight" type="range" min="0" max="100" step="5" value={weight} onChange={e=>W(+e.target.value)}/>
 <label htmlFor="risk-shock">Company price decline: {shock}%</label><input id="risk-shock" type="range" min="0" max="100" step="5" value={shock} onChange={e=>S(+e.target.value)}/>
 <p aria-live="polite"><strong>Portfolio loss: {loss.toFixed(1)}%</strong><br/><span data-testid="risk-remaining">Remaining value: {money(10000*(1-loss/100))}</span></p>
 <div aria-hidden="true" style={{height:12,background:"#b95d59",borderRadius:6,overflow:"hidden"}}><div style={{height:"100%",width:(100-loss)+"%",background:"#469c96"}}/></div>
 <p className="note">All other holdings are assumed unchanged. This is a hypothetical stress example, not a prediction or recommended allocation.</p></section>
 <section className="panel"><h3>The cost of fees</h3><p>Hypothetical starting value: $10,000.</p>
 <label htmlFor="fee-years">Years: {years}</label><input id="fee-years" type="range" min="1" max="40" value={years} onChange={e=>Y(+e.target.value)}/>
 <label htmlFor="fee-gross">Assumed gross annual return: {gross}%</label><input id="fee-gross" type="range" min="-5" max="12" value={gross} onChange={e=>G(+e.target.value)}/>
 {([{id:"a",fee:feeA,set:A},{id:"b",fee:feeB,set:B}]).map(f=><div key={f.id}><label htmlFor={"fee-"+f.id}>Fund {f.id.toUpperCase()} annual fee: {f.fee.toFixed(2)}%</label><input id={"fee-"+f.id} type="range" min="0" max="2.5" step=".05" value={f.fee} onChange={e=>f.set(+e.target.value)}/></div>)}
 <div aria-live="polite">{[{name:"A",v:value(feeA),color:"#469c96"},{name:"B",v:value(feeB),color:"#c0a16b"}].map(f=><div key={f.name}><p>Fund {f.name}: <strong>{money(f.v)}</strong></p><div aria-hidden="true" style={{height:10,background:"#263341",borderRadius:5}}><div style={{height:"100%",width:100*f.v/Math.max(value(feeA),value(feeB))+"%",background:f.color,borderRadius:5}}/></div></div>)}</div>
 <p className="note">Constant assumed returns; annual fees deducted after growth. Excludes taxes, trading costs and contributions. Not a forecast.</p><a href="https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/mutual-fund-and-etf-fees-and-expenses-investor-bulletin" target="_blank" rel="noreferrer">SEC investor education: fees ↗</a></section></div>
 <p className="note">Original educational explanations and illustrative calculations. No specific securities, personal financial information, recommendations or live market data. No SEC endorsement implied.</p></section>
}
