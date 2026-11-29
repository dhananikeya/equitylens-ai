import pandas as pd
import streamlit as st

from research_experience import render_home_discovery, render_watchlist
from ui_components import format_utc_timestamp, section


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
        <h1 class="el-ref-title">Understand companies.<span>Start with the evidence.</span></h1>
        <p class="el-ref-copy">Explore public-company financials, SEC filings, industry comparisons and market context in one independent research workspace.</p>
        <p class="el-ref-access">Free to explore · No account required · No subscription</p>
        <p class="el-ref-credit">Independently created by Keya Dhanani</p>
        </div>
        <h2 class="el-ref-heading">Choose your research workspace</h2>
        <div class="el-ref-grid">
        <a class="el-ref-card" href="?section=Company%20Research" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5 5"/></svg><span class="el-ref-label">Research a company</span><span class="el-ref-description">Financials, business models and risks</span></a>
        <a class="el-ref-card" href="?section=Industry%20Comparison" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 3v18h18M7 7h9M7 12h14M7 17h10"/></svg><span class="el-ref-label">Compare companies</span><span class="el-ref-description">Growth, margins and peer research</span></a>
        <a class="el-ref-card" href="?section=Market%20Monitor" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m2 12 6-6 5 5 9-9M4 21v-4M9 21v-8M14 21v-5M19 21V10"/></svg><span class="el-ref-label">Explore markets</span><span class="el-ref-description">Market movements and economic data</span></a>
        <a class="el-ref-card" href="?section=Filings" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3h8l5 5v13H9M15 3v5h5M7 3v7"/><circle cx="6.5" cy="14.5" r="3.5"/><path d="m9 17 3 3"/></svg><span class="el-ref-label">Track SEC filings</span><span class="el-ref-description">Original corporate disclosures</span></a>
        <a class="el-ref-card" href="?section=Learn" target="_self"><svg class="el-ref-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5C8 2 4 3 2 4v15c3-1 7-1 10 2 3-3 7-3 10-2V4c-2-1-6-2-10 1ZM12 5v16"/></svg><span class="el-ref-label">Learn the basics</span><span class="el-ref-description">Financial education and concepts</span></a>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption("Educational research, not investment advice.")

    homepage_proof = st.columns(4)
    homepage_proof[0].metric("Companies", f"{len(company_universe):,}")
    homepage_proof[1].metric(
        "Industries",
        f"{company_universe['Industry'].nunique():,}",
    )
    homepage_proof[2].metric(
        "SEC filing feeds",
        (
            f"{sec_synced_companies:,}"
            if sec_summary.get("_ready")
            else "Updating"
        ),
    )
    homepage_proof[3].metric(
        "Structured research",
        f"{len(deep_research_tickers):,}",
    )
    st.caption(
        "Coverage universe and completed structured research are tracked separately. "
        "Primary-source SEC filings remain accessible even while deeper research is being expanded."
    )

    render_home_discovery(
        st,
        company_universe,
        open_company_research,
        sec_summary,
    )
    render_watchlist(
        st,
        company_data,
        open_company_research,
    )

    with st.expander("Coverage & sources"):
        coverage_sec_copy = (
            f"{sec_synced_companies:,} companies with synced SEC filings"
            if sec_summary.get("_ready")
            else "SEC filing coverage index refreshing"
        )
        sec_index_updated = format_utc_timestamp(
            sec_summary.get("generated_at_utc"),
            fallback="Refresh in progress",
        )
        st.caption(
            f"{len(company_universe):,} companies · "
            f"{company_universe['Industry'].nunique():,} industries · "
            f"{coverage_sec_copy} · SEC index: {sec_index_updated}"
        )
        st.write(
            "Company coverage and completed research are different. "
            "Some companies have market data and filings while structured analysis is still being added."
        )
        st.markdown(
            "**Reported:** taken from a company disclosure. "
            "**Calculated:** derived from reported figures. "
            "**Research summary:** context based on available disclosures."
        )
        st.caption(
            "Primary sources: SEC EDGAR and company disclosures. "
            "Market-data sources are identified in each view."
        )

    section("Recently updated", "Latest SEC filings detected")
    recent_filing_rows = [
        {
            "Company": (
                f"{row.get('ticker', '')} · {row.get('company', '')}"
            ).strip(" ·"),
            "Filed": row.get("filing_date", ""),
            "Form": row.get("form", ""),
            "Description": row.get("description", ""),
            "SEC Filing": row.get("url", ""),
            "Research": (
                research_link(row.get("ticker", ""))
                if row.get("ticker")
                else ""
            ),
        }
        for row in sec_summary.get("recent_filings", [])[:5]
        if row.get("filing_date")
    ]

    if recent_filing_rows:
        st.dataframe(
            pd.DataFrame(recent_filing_rows),
            use_container_width=True,
            hide_index=True,
            column_config={
                "SEC Filing": st.column_config.LinkColumn(
                    "SEC Filing",
                    display_text="Open filing",
                ),
                "Research": st.column_config.LinkColumn(
                    "Research",
                    display_text="Open company research",
                )
            },
        )
        st.caption(
            "The filing monitor checks covered companies automatically. "
            f"Coverage index generated: {format_utc_timestamp(sec_summary.get('generated_at_utc'))}. "
            "Newly detected filings may appear before EquityLens has standardized every financial or qualitative field."
        )
    else:
        st.caption(
            "Recent SEC filing activity will appear here as the automated filing monitor populates."
        )
