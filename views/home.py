import streamlit as st
import streamlit.components.v1 as components



def render_home(
    company_universe,
    sec_synced_companies,
    sec_summary,
    deep_research_tickers,
    company_data,
    open_company_research,
    navigate_to,
    research_link,
):
    # Market ticker: provider attribution only, no separate source caption.
    components.html(
        "<!doctype html><html lang=\"en\"><head><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><style>body{margin:0;background:#091318;color:#a9b8c7;font:12px Arial,sans-serif}a{color:#6ed9c6}</style></head><body><div class=\"tradingview-widget-container\"><div class=\"tradingview-widget-container__widget\"></div><div class=\"tradingview-widget-copyright\"><a href=\"https://www.tradingview.com/markets/\" rel=\"noopener nofollow\" target=\"_blank\"><span class=\"blue-text\">Market ticker</span></a><span class=\"trademark\"> by TradingView</span></div><script type=\"text/javascript\" src=\"https://s3.tradingview.com/external-embedding/embed-widget-ticker-tape.js\" async>{\"symbols\":[{\"proName\":\"AMEX:SPY\",\"title\":\"S&P 500 ETF\"},{\"proName\":\"NASDAQ:QQQ\",\"title\":\"Nasdaq-100 ETF\"},{\"proName\":\"NASDAQ:AAPL\",\"title\":\"Apple\"},{\"proName\":\"NASDAQ:MSFT\",\"title\":\"Microsoft\"},{\"proName\":\"NASDAQ:NVDA\",\"title\":\"NVIDIA\"},{\"proName\":\"NASDAQ:AMZN\",\"title\":\"Amazon\"},{\"proName\":\"NASDAQ:GOOGL\",\"title\":\"Alphabet\"},{\"proName\":\"NASDAQ:META\",\"title\":\"Meta\"},{\"proName\":\"NASDAQ:TSLA\",\"title\":\"Tesla\"},{\"proName\":\"NYSE:JPM\",\"title\":\"JPMorgan\"},{\"proName\":\"NASDAQ:PLTR\",\"title\":\"Palantir\"}],\"colorTheme\":\"dark\",\"locale\":\"en\",\"showSymbolLogo\":true,\"isTransparent\":false,\"displayMode\":\"adaptive\"}</script></div></body></html>",
        height=90,
        scrolling=False,
    )
    # Keep the reference landing page independent of legacy dashboard styles.
    st.markdown(
        """
        <style>
        .el-reference-home{background:#091318;border-radius:20px;padding:clamp(20px,3vw,38px);color:#eef3f5}
        .el-reference-home .el-ref-intro{padding:clamp(12px,3vw,38px) 0 30px;border-bottom:1px solid #30434d;margin-bottom:28px}
        .el-reference-home h1.el-ref-title{font-family:inherit!important;font-size:clamp(1.8rem,3.4vw,3rem)!important;font-weight:650!important;line-height:1.3!important;letter-spacing:-.035em!important;color:#eef3f5!important;margin:0 0 16px!important}
        .el-reference-home .el-ref-title span{display:block;color:#96a5af!important;margin-top:14px}
        .el-reference-home .el-ref-copy{font-size:clamp(1rem,1.7vw,1.25rem)!important;line-height:1.65;color:#b5c5d4!important;margin:0 0 16px}
        .el-reference-home .el-ref-access{color:#6ed9c6!important;font-size:1rem!important;font-weight:500;margin:0 0 12px}
        .el-reference-home .el-ref-credit{color:#c1c7cc!important;font-size:.95rem;margin:0}
        .el-reference-home h2.el-ref-heading{font-size:clamp(1.25rem,2vw,1.65rem)!important;font-weight:650!important;color:#eef3f5!important;letter-spacing:-.025em!important;margin:0 0 18px!important}
        .el-ref-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
        .el-reference-home a.el-ref-card{display:flex;flex-direction:column;align-items:flex-start;gap:12px;min-width:0;min-height:128px;padding:20px;background:#101e26;border:1px solid #344c58;border-radius:11px;color:#eef3f5!important;text-decoration:none!important;transition:background .15s,border-color .15s}
        .el-reference-home a.el-ref-card:hover{background:#152a32;border-color:#6ed9c6;text-decoration:none!important}
        .el-reference-home a.el-ref-card:focus-visible{outline:2px solid #6ed9c6;outline-offset:3px}
        .el-ref-icon{width:27px;height:27px;color:#6ed9c6;display:block}
        .el-ref-card .el-ref-label{font-size:clamp(1.05rem,1.8vw,1.35rem);font-weight:550;line-height:1.3;color:#eef3f5!important}
        .el-ref-card .el-ref-description{font-size:.95rem;line-height:1.5;color:#a9b8c7!important}
        @media(max-width:600px){.el-ref-grid{grid-template-columns:1fr}.el-reference-home{padding:18px}.el-ref-card{min-height:110px!important;padding:16px!important}.el-reference-home .el-ref-intro{padding:12px 0 24px}}
        @media(prefers-reduced-motion:reduce){.el-reference-home a.el-ref-card{transition:none}}
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="el-reference-home">
        <div class="el-ref-intro">
        <h1 class="el-ref-title">Beyond the stock price.<span>Understand the business behind it.</span></h1>
        <p class="el-ref-copy">Understand what companies promise, what they deliver and what changes over time. Start with a concise investor brief, then explore financial performance, business risks and original corporate disclosures.</p>
        <p class="el-ref-access">Free to explore · No account required · No subscription</p>
        <p class="el-ref-credit">Independently created by Keya Dhanani</p>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("#### Find a company")
    choices = {}
    for _, row in company_universe.iterrows():
        ticker = str(row.get("Ticker", "")).strip().upper()
        name = str(row.get("Company", "")).strip()
        if ticker and ticker.lower() != "nan":
            choices[f"{ticker} · {name}"] = ticker
    if choices:
        selected = st.selectbox("Search by name or ticker", sorted(choices), index=None, placeholder="e.g. AAPL, NVIDIA or American Express", key="home_investor_search")
        if selected:
            st.button("Open investor brief", type="primary", key="home_open_investor_brief", on_click=open_company_research, args=(choices[selected],), use_container_width=True)
    st.caption("Independent educational research, not investment advice. Management accountability and filing-change coverage are being developed; availability varies by company.")

    st.markdown(
        """
        <div class="el-reference-home">
        <h2 class="el-ref-heading">Explore research tools</h2>
        <div class="el-ref-grid">
        <a class="el-ref-card" href="?section=Company%20Research" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5 5"/></svg><span class="el-ref-label">Research a company</span><span class="el-ref-description">Investor brief, financial growth, business strategy and source evidence</span></a>
        <a class="el-ref-card" href="?section=Industry%20Comparison" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 3v18h18M7 7h9M7 12h14M7 17h10"/></svg><span class="el-ref-label">Compare companies</span><span class="el-ref-description">Growth, margins and peer research</span></a>
        <a class="el-ref-card" href="?section=Market%20Monitor" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m2 12 6-6 5 5 9-9M4 21v-4M9 21v-8M14 21v-5M19 21V10"/></svg><span class="el-ref-label">Explore markets</span><span class="el-ref-description">Market movements and economic data</span></a>
        <a class="el-ref-card" href="?section=Filings" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3h8l5 5v13H9M15 3v5h5M7 3v7"/><circle cx="6.5" cy="14.5" r="3.5"/><path d="m9 17 3 3"/></svg><span class="el-ref-label">Track SEC filings</span><span class="el-ref-description">Original corporate disclosures</span></a>
        <a class="el-ref-card" href="?section=Learn" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5C8 2 4 3 2 4v15c3-1 7-1 10 2 3-3 7-3 10-2V4c-2-1-6-2-10 1ZM12 5v16"/></svg><span class="el-ref-label">Learn the basics</span><span class="el-ref-description">Financial education and concepts</span></a>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
