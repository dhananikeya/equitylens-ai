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
    with st.expander("Help improve EquityLens · voluntary beta feedback", expanded=False):
        st.caption("No account needed. This form does not request names, email addresses, portfolio details or financial information. Feedback is prepared in this browser session; downloading it does not send it to EquityLens.")
        with st.form("equitylens_beta_feedback"):
            profile = st.selectbox("Research experience", PROFILES, index=len(PROFILES)-1)
            tasks = st.multiselect("Which tools did you try?", TASKS)
            issues = st.multiselect("What problems did you encounter?", ISSUES)
            options = ["Not rated", "1", "2", "3", "4", "5"]
            ratings = {label: st.selectbox(label + " (1 = low, 5 = high)", options, key="feedback_rating_"+str(i)) for i,label in enumerate(RATINGS)}
            submitted = st.form_submit_button("Prepare anonymous feedback")
        if submitted:
            if "Not rated" in ratings.values():
                st.session_state.pop("equitylens_feedback_export", None)
                st.warning("Please rate each question before preparing feedback.")
            else:
                payload = make_feedback(profile, tasks, issues, {key:int(value) for key,value in ratings.items()})
                st.session_state["equitylens_feedback_export"] = json.dumps(payload, indent=2)
        prepared = st.session_state.get("equitylens_feedback_export")
        if prepared:
            st.caption("Feedback prepared, not submitted. Download and share it with the founder through your existing beta-testing contact.")
            st.download_button("Download feedback (JSON)", data=prepared, file_name="equitylens_beta_feedback.json", mime="application/json", key="download_beta_feedback")
            if st.button("Clear prepared feedback", key="clear_beta_feedback"):
                st.session_state.pop("equitylens_feedback_export", None)
                st.rerun()
