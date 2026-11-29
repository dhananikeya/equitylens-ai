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
    st.markdown(
        f"""
        <div class="el-product-hero el-tool-hero el-public-home">
            <div class="el-eyebrow">OPEN PUBLIC RESEARCH</div>
            <h1 class="el-product-title">
                Understand companies.<br>
                <span>Start with the evidence.</span>
            </h1>
            <p class="el-product-subtitle">
                Explore public-company financials, SEC filings, industry comparisons and market context in one independent research workspace.
            </p>
            <p class="el-home-access">Free to explore · No account required · No subscription</p>
            <div class="el-home-cta"><a class="el-home-primary" href="?section=Company%20Research" target="_self">Explore companies <span aria-hidden="true">↗</span></a><a class="el-home-secondary" href="?section=Filings" target="_self">Browse SEC filings</a></div>
            <div class="el-badges">
                <span class="el-badge">{len(company_universe):,}-company universe</span>
                <span class="el-badge">{company_universe['Industry'].nunique():,} industries</span>
                <span class="el-badge">SEC EDGAR sourced</span>
                <span class="el-badge">Direct filing links</span>
            </div>
            <div class="el-home-credit">
                Independently created by Keya Dhanani · Educational research, not investment advice.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    section("Explore the platform", "Choose your research workspace")
    quick_actions = [
        (
            "Research a company",
            "Company Research",
            "Financials, business context, risks, and original filings.",
        ),
        (
            "Compare companies",
            "Industry Comparison",
            "Compare growth, margins, and business models across peers.",
        ),
        (
            "Explore markets",
            "Market Monitor",
            "Market movement, heat maps, rates, and economic releases.",
        ),
        (
            "Track SEC filings",
            "Filings",
            "Search corporate disclosures and open the original documents.",
        ),
        (
            "Learn the basics",
            "Learn",
            "Plain-language explanations of financial terms and concepts.",
        ),
    ]
    action_columns = st.columns(2)
    for action_index, (label, destination, description) in enumerate(quick_actions):
        with action_columns[action_index % 2]:
            st.button(
                label,
                key=f"home_action_{action_index}",
                on_click=navigate_to,
                args=(destination,),
                use_container_width=True,
                type="primary" if action_index == 0 else "secondary",
            )
            st.caption(description)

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
