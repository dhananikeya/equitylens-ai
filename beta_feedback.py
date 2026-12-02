"""Voluntary, account-free beta feedback. No automatic tracking or identifiers."""
import json
from datetime import datetime, timezone

PROFILES = ("New investor", "Intermediate investor", "Experienced investor", "Student", "Other", "Prefer not to answer")
TASKS = ("Company search", "Investor brief", "Financial analysis", "Management accountability", "SEC filings", "Industry intelligence", "PDF report")
ISSUES = ("Hard to navigate", "Slow loading", "Missing information", "Possible data error", "Confusing terminology", "Broken feature", "No issue")
RATINGS = ("Ease of use", "Clarity", "Research usefulness", "Source transparency", "Likelihood of returning")

def make_feedback(profile, tasks, issues, ratings):
    if profile not in PROFILES:
        raise ValueError("Unknown profile")
    if not isinstance(ratings, dict) or set(ratings) != set(RATINGS):
        raise ValueError("Complete all ratings")
    if any(type(value) is not int or not 1 <= value <= 5 for value in ratings.values()):
        raise ValueError("Ratings must be integers from 1 to 5")
    if any(task not in TASKS for task in tasks) or any(issue not in ISSUES for issue in issues):
        raise ValueError("Unknown feedback category")
    return {"schema_version": 1, "date_utc": datetime.now(timezone.utc).date().isoformat(),
            "profile": profile, "tasks": list(dict.fromkeys(tasks)), "issues": list(dict.fromkeys(issues)),
            "ratings": dict(ratings)}

def render_beta_feedback(st):
    st.markdown("""
    <style>
    .el-feedback-hero{padding:clamp(20px,4vw,44px);margin:8px 0 22px;border:1px solid #26474f;border-radius:18px;background:radial-gradient(ellipse at 92% 15%,#134b48 0%,transparent 55%),linear-gradient(125deg,#0e1b25,#0a2027)}
    .el-feedback-hero h1{font-size:clamp(1.8rem,4vw,3rem);letter-spacing:-.04em;line-height:1.12;color:#edf7fa;margin:.4rem 0 .6rem;padding:0}
    .el-feedback-hero h1 span{color:#65e2d0}
    .el-feedback-hero p{color:#adbec8;max-width:680px;margin:0;line-height:1.55}
    .el-feedback-kicker{color:#70e2cf;font-size:.72rem;font-weight:700;letter-spacing:.14em}
    .st-key-beta_feedback_page [data-testid="stVerticalBlockBorderWrapper"]{border-color:#29434c;border-radius:13px}
    .el-feedback-step{display:flex;align-items:center;gap:12px;margin:2px 0 12px;color:#eff7f9}
    .el-feedback-step b{color:#6de1ce;background:#133b3d;border:1px solid #285d5c;border-radius:9px;padding:7px 10px;font-size:.8rem}
    .el-feedback-step strong{font-size:1.1rem}
    .st-key-beta_feedback_page [data-testid="stFormSubmitButton"] button{background:#5ce0cd!important;border:1px solid #80f3e0!important;color:#072b2a!important;font-weight:700;border-radius:9px;min-height:46px}
    .st-key-beta_feedback_page [data-testid="stRadio"] [role="radiogroup"]{gap:.45rem;flex-wrap:wrap}
    .st-key-beta_feedback_page [data-testid="stRadio"] label{border:1px solid #35525c;border-radius:8px;padding:5px 10px;min-height:38px}
    .st-key-beta_feedback_page [data-testid="stRadio"] label:has(input:checked){background:#174341;border-color:#66d7c8}
    .st-key-beta_feedback_page [data-testid="stRadio"] label:focus-within{outline:2px solid #6de1ce;outline-offset:2px}
    </style>
    <div class="el-feedback-hero"><div class="el-feedback-kicker">EQUITYLENS / VOLUNTARY BETA</div>
    <h1>Help shape <span>EquityLens.</span></h1>
    <p>Better research starts with your experience. Tell us what worked, what didn't, and how we can make company research easier.</p></div>
    """, unsafe_allow_html=True)
    with st.container(key="beta_feedback_page"):
        with st.form("equitylens_beta_feedback", border=False):
            with st.container(border=True):
                st.markdown('<div class="el-feedback-step"><b>01</b><strong>Your research experience</strong></div>', unsafe_allow_html=True)
                profile = st.selectbox("Research experience", PROFILES, index=len(PROFILES)-1)
            with st.container(border=True):
                st.markdown('<div class="el-feedback-step"><b>02</b><strong>Your research workflow</strong></div>', unsafe_allow_html=True)
                tasks = st.multiselect("Which EquityLens tools did you try?", TASKS, placeholder="Select tools you explored")
                issues = st.multiselect("What problems did you encounter?", ISSUES, placeholder="Select any issues")
            with st.container(border=True):
                st.markdown('<div class="el-feedback-step"><b>03</b><strong>Rate your experience</strong></div>', unsafe_allow_html=True)
                st.caption("1 = low · 5 = high. Choose one rating for each question.")
                descriptions = ("How easy was the website to navigate?", "How understandable was the information?", "How helpful was the research?", "How clear were the sources?", "How likely are you to use EquityLens again?")
                ratings = {}
                for i, (label, description) in enumerate(zip(RATINGS, descriptions)):
                    if i:
                        st.divider()
                    left, right = st.columns([1.2, 1])
                    with left:
                        st.markdown("**" + label + "**")
                        st.caption(description)
                    with right:
                        ratings[label] = st.radio(label, [1,2,3,4,5], index=None, horizontal=True, key="feedback_rating_v2_"+str(i), label_visibility="collapsed")
            with st.container(border=True):
                st.markdown("**Your privacy matters.**")
                st.caption("No name, email or financial details requested. Prepare and download your feedback, then share it voluntarily with the founder. Nothing is automatically submitted.")
                submitted = st.form_submit_button("Prepare feedback", type="primary", use_container_width=True)
        if submitted:
            if any(value is None for value in ratings.values()):
                st.session_state.pop("equitylens_feedback_export", None)
                st.warning("Please rate each question before preparing feedback.")
            elif "No issue" in issues and len(issues)>1:
                st.session_state.pop("equitylens_feedback_export", None)
                st.warning("Select either No issue or the issues you encountered.")
            else:
                payload = make_feedback(profile, tasks, issues, ratings)
                st.session_state["equitylens_feedback_export"] = json.dumps(payload, indent=2)
        prepared = st.session_state.get("equitylens_feedback_export")
        if prepared:
            st.success("Feedback prepared. Download it to share with the founder.")
            st.download_button("Download feedback (JSON)", data=prepared, file_name="equitylens_beta_feedback.json", mime="application/json", key="download_beta_feedback", use_container_width=True)
            if st.button("Clear prepared feedback", key="clear_beta_feedback"):
                st.session_state.pop("equitylens_feedback_export", None)
                st.rerun()
