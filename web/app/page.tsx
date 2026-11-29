import Link from "next/link";
import data from "../../intelligence/src/company-data.json";
const workspaces=[
 ["01","Company Research","Financial statements, business models, risks and primary disclosures.","/research/"],
 ["02","Industry Comparison","Compare reported financial performance and margins across peers.","/industry/"],
 ["03","Market Monitor","Explore stored market movements and official economic sources.","/market/"],
 ["04","Filing Tracker","Search collected SEC disclosures and inspect original documents.","/filings/"],
 ["05","Intelligence","Explore relationships between companies, financials and evidence.","/intelligence/"],
 ["06","Learn","Build financial literacy through concepts and guided research.","/learn/"]
];
export default function Home(){
 const industries=new Set(data.companies.map(c=>c.industry).filter(Boolean)).size;
 return <main className="page home-page">
 <section aria-label="Market ticker"><p className="note">Market ticker · TradingView · Quotes may be delayed</p><iframe title="TradingView market ticker" src="/market-ticker.html" width="100%" height="100" style={{border:0,display:"block"}} loading="lazy" /></section><section className="home-hero"><p className="eyebrow">EQUITYLENS AI · OPEN PUBLIC RESEARCH</p><h1>Understand companies.<br/><span>Start with the evidence.</span></h1><p className="lede">Explore public-company financials, SEC filings, industry comparisons and market context in one independent research workspace.</p><p className="open-access">Free to explore · No account required · No subscription</p><div className="actions"><Link className="primary" href="/research/">Research a company ↗</Link><Link className="secondary" href="/filings/">Explore SEC filings</Link></div><p className="note">Independently created by Keya Dhanani · Educational research, not investment advice.</p></section>
 <section className="home-coverage" aria-label="Research coverage"><div><strong>{data.companies.length}</strong><span>Companies in universe</span></div><div><strong>{industries}</strong><span>Industry classifications</span></div><div><strong>{data.generatedAt?.slice(0,10)||"Unavailable"}</strong><span>SEC snapshot date</span></div></section>
 <section aria-labelledby="workspaces"><p className="eyebrow">EXPLORE THE PLATFORM</p><h2 id="workspaces">Choose your research workspace</h2><div className="home-workspaces">{workspaces.map(([number,title,description,href])=><Link className="workspace-link" key={href} href={href}><span className="workspace-index">{number}</span><h3>{title} <span aria-hidden="true">↗</span></h3><p>{description}</p></Link>)}</div></section>
 <section className="home-method"><h2>Evidence before interpretation.</h2><p>Reported figures, calculated metrics and research summaries are distinguished throughout EquityLens. Company coverage does not mean every company has complete structured analysis.</p><Link href="/learn/">Understand our research terminology ↗</Link></section>
 <p className="note">V2 development preview. Market data is snapshot-based; live feeds and complete registration-history retrieval remain in Streamlit.</p></main>;
}
