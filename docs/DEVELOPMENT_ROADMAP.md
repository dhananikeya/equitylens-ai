# EquityLens AI — development and release register

Last reviewed: 2026-11-29. Status is evidence-based, not a live dashboard. Update after each verified milestone.
Budget target: $0; no paid services without owner approval.
Production: main / Streamlit. Development: equitylens-v2 (public GitHub branch, NOT private). Do not commit unlicensed data or credentials to any branch.

## Gates
- [ ] Define feature, destination and source requirements.
- [ ] Record source terms, permissions, display, storage, redistribution, attribution, rate limits and review date.
- [ ] Build isolated prototype using permitted or synthetic data.
- [ ] Integrate on V2 only.
- [ ] Pass unit, desktop/mobile, security and data validation tests.
- [ ] Owner release approval and licensing clearance.
- [ ] Deploy and verify public behavior; document rollback.

## Feature register
| Feature | Destination | Current stage | Next gate |
|---|---|---|---|
| Five-card homepage | Home | Production code committed | Verify latest deployment |
| TradingView ticker | Home | Production embed, attributed | Verify live display; retain attribution |
| Custom ticker | Home | Standalone synthetic prototype | Licensed feed + browser tests; no release |
| SEC issuer directory | Company Research | V2 integration; 10,400 records retrieved, 514 original ticker matches | Production-safe source replacement; daily refresh and deployment |
| Financial statements | Company Research | Existing research | Verify every stored dataset's provenance |
| Industry comparisons | Industry Comparison | Existing research | Remove unverified market inputs; verify classification rights |
| Filing archive | Filings | Existing research | Verify data freshness and public access |
| Filing excerpt comparison | Filings | V2 implemented and last V2 workflow passed | Verify current regression tests; release review |
| Automatic filing extraction | Filings | Three-issuer pilot integrated; V2 tests passed | Independent section-boundary review and wider coverage |
| Global inflation map | Market Monitor / Macro | Integrated; mocked browser tests and real API CI retrieval passed | Real browser connectivity and release review |
| Global macro expansion | Market Monitor / Macro | Planning | Check each indicator's source and license |
| Knowledge graph | Intelligence (V2) | Disclosure evidence chain integrated | Dedicated browser tests and provenance review |
| Financial anomaly detection | Company Research / Intelligence | Planning | Comparable SEC periods and units; tests |
| Economic Scenario Lab | Intelligence | Planning | Synthetic/verified SEC inputs; assumptions, no advice |
| Education | Learn | Existing research | Verify links, source notices, terms |
| Governance register | Repository documentation | Created | Enforce release gates; review source inventory |
| Public V2 deployment | Entire platform | Not released | Licensing, tests, owner approval and hosting terms |
| Palantir Foundry | Intelligence / backend | Awaiting access | Actual authorized Foundry environment; no claim of integration |

## Current evidence
V2 workflow 46249148562 and four companion workflows passed at revision 79b911c1f9b67d7a280e2f5aa026c1f103b0d09b. This predates this register and does not verify latest production restrictions.
Production restrictions committed through 00e8373fd8d7dafbe9b1f033fa6d4c6b81b39698; connector only returns PR-triggered runs, no verification available for that main revision.

## Release blockers
- Yahoo Finance, Finviz, Bloomberg and CheckMySwap: public-display rights not established. Production fetch guards committed, but historical datasets and residual display require review.
- Twelve Data: no public-display license established; verify no active or stored data before release.
- Finviz CSV remains publicly accessible in repository/history; removing numeric display alone does not resolve redistribution. Plan source replacement and obtain owner approval for repository visibility/history changes.
- FRED series-specific rights and New York Fed reference-rate notices not fully verified.
- V2 must not be publicly deployed with restricted datasets. Public GitHub branch is not a private sandbox.
- No claim of guaranteed legal compliance; ambiguous rights require written provider permission or qualified legal advice.

## Legal issue escalation
Record source, feature, exact clause/official URL, affected code/data, public exposure, uncertainty, mitigation, whether owner action is needed, and evidence of resolution. Unknown rights = no new public display. Never treat attribution or free access as permission.

## Inflation validation milestone
- Approved standalone design; simulated observations removed from connected prototype.
- Added scripts/refresh_world_bank_inflation.py, scripts/test_world_bank_inflation.py and .github/workflows/world-bank-inflation.yml at revision 5c0a02d30880e7a69bdf84f2e70b77ab8d16d746.
- CI status not yet verified: connector returned no PR-triggered runs for that revision. No actual observations verified, no production deployment.
- Source attribution: World Bank, IMF International Financial Statistics; indicator FP.CPI.TOTL.ZG; CC BY 4.0 subject to source-specific exceptions. Map geometry: Natural Earth public domain.

## Verified World Bank milestone (2026-11-29)
- Run https://github.com/dhananikeya/equitylens-ai/actions/runs/46256324729 passed all four inflation tests and actual API retrieval; all six companion workflow results for revision 7053d68d45a378e063cb17b7392350f00ce7f570 succeeded (six total including inflation).
- Directory: 217 economies; valid observations: 2023=177, 2024=176, 2025=169. US 2023=4.11633838374487, 2024=2.94952520485207. These are source economy counts, not geometry match counts.
- Artifact 15308257023 is retained for seven days; no deployment or permanent snapshot yet. Browser retrieval, geometry matching, attribution rendering and release approval remain pending.
- Maintenance: GitHub warns checkout/setup-python/upload-artifact v4/v5/v4 target deprecated Node.js 20; plan verified upgrades before release.

## Proposed education workstream: investment literacy
- Motivation: distinguish financial statement research from investment recommendations; avoid encouraging excessive trading.
- Destination: Learn / Investing fundamentals. Planning only, pending owner approval.
- Topics: diversification, concentration risk, low-cost index funds and ETFs, expense ratios, benchmarks, uncertainty, distinction between company quality and investment suitability.
- Prototype: original educational explanations and hypothetical examples; no personalized allocations, buy/sell signals, return guarantees, third-party fund data or unlicensed material.
- Review: primary investor-education sources and applicable terms, calculation accuracy, neutral wording, risk disclosures and legal review if personalized advice is proposed.

## Investment literacy implementation milestone
- Learn / Investing Fundamentals integrated at 50bb2f93b7e48f1540f6d8e256878c51b9142ee0. Six existing workflows passed for that revision.
- Dedicated Playwright regression tests added at 292b7edd4f12721661ca48977765726711733280: default and extreme concentration losses, equal fees, negative returns, disclosures and component overflow, on desktop and mobile configurations.
- Dedicated test execution pending verification; no production deployment. No market-data dependency or personalized investment recommendations.

## Filing and evidence graph milestone
- Investment literacy corrected regression suite passed at run 46321343351.
- Integrated inflation map browser suite passed at run 46321613472; actual browser API connectivity remains unverified.
- Real SEC retrieval/extraction run 46322040900: nine unit tests passed; six filings extracted; three issuer pairs compared (Apple 29, Microsoft 36, Alphabet 22 text-change groups). Independent boundary accuracy review remains outstanding.
- Automatic filing comparison UI and build-time metadata snapshot passed seven workflows at revision 361ed760bd984e0e1dc8927f0780214a75f9e555, V2 run 46322416576. No issuer text redistributed.
- Disclosure evidence chain integrated at 788c0049691acf1e4cc755058ebaaa66247963aa; dedicated tests added, results pending. Pilot only, no inferred relationships. Legacy Finviz-derived universe remains a release blocker. No production deployment.

## Financial change screening pilot
- Integrated deterministic quarterly screening in Intelligence at b34f37d138ca3660a0d2836b3c92536564c92529. Existing curated quarterly dataset has 22 records; source comparability and units require independent review.
- Flags: absolute relative change >=25% for positive baseline and nonnegative current value, margin movement >=5 percentage points, strict profit/loss reversal. No statistical inference, fraud diagnosis, peer ranking or forecast. Missing or unsuitable baselines suppress relative percentages.
- Added Playwright calculation and UI tests; execution pending. Debt/cash flow and longer historical statistical screening remain planned. Disclosure evidence dedicated test run not yet returned by connector. No production deployment.

## Economic Scenario Lab pilot
- Integrated synthetic annual income statement sensitivity model at 52cb970288f5a1d0dcae74c0f9134a3a3efe039d. Baseline USD millions: revenue 100, direct cost 55, operating expense 25, debt 40, rate 5%; baseline pretax 18.
- Independent revenue, direct-cost, operating expense, rate shock and repricing exposure controls. No automatic CPI-to-company mapping, taxes, forecast, personalized advice or actual company input. New calculation and desktop/mobile tests added; results pending.
- Six of seven workflows passed on abc0ba144b5dd471a6caf81503f3e2f7d09b1052 at first check; V2 browser suite running. No production deployment or new paid dependency.

## Financial screening regression investigation
- V2 run 46361769078: compilation and audit passed; 26 tests passed, two browser tests failed selecting RBRK, absent from legacy universe despite curated quarterly coverage. Disclosure evidence and screening calculation tests passed.
- Browser fixture changed to DDOG, confirmed in both legacy universe and curated quarterly records (revenue 1121454000 versus 826760000). This corrects the test fixture, not the underlying coverage mismatch. Reconcile issuer coverage with SEC-derived identifiers before release.
- Scenario lab integrated and tests added. New regression results not yet verified. Production unchanged.
