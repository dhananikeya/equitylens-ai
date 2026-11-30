import type {Metadata} from "next";
import Link from "next/link";
import "./globals.css";
export const metadata:Metadata={title:"EquityLens AI | Research",description:"Source-linked public company research. Free and educational."};
export default function Layout({children}:{children:React.ReactNode}){
 return <html lang="en"><body><header className="shell"><Link href="/" className="brand">EquityLens <span>AI</span></Link><nav aria-label="Main navigation"><Link href="/">Home</Link><Link href="/research/">Company Research</Link><Link href="/industry/">Industry Comparison</Link><Link href="/market/">Market Monitor</Link><Link href="/intelligence/">Intelligence</Link><Link href="/filings/">Filings</Link><Link href="/learn/">Learn</Link></nav><span className="edition">V2 preview</span></header>{children}<footer className="footer">Independent educational research · Not investment advice · No live Foundry connection</footer></body></html>;
}
