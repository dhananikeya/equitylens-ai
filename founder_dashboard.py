"""Local founder dashboard. Run: streamlit run founder_dashboard.py
Do not deploy this as a public page or commit tester exports.
"""
import json
from collections import Counter
from datetime import date
from statistics import mean
from beta_feedback import PROFILES, TASKS, ISSUES, RATINGS

MAX_BYTES = 64 * 1024

def parse_feedback(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("Feedback file exceeds 64 KB")
    data = json.loads(raw)
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Unsupported feedback format")
    if set(data) != {"schema_version", "date_utc", "profile", "tasks", "issues", "ratings"}:
        raise ValueError("Unexpected fields; only minimal feedback exports are accepted")
    date.fromisoformat(data["date_utc"])
    if data["profile"] not in PROFILES:
        raise ValueError("Invalid profile")
    for field, allowed in (("tasks", TASKS), ("issues", ISSUES)):
        values = data[field]
        if not isinstance(values, list) or any(not isinstance(v, str) or v not in allowed for v in values):
            raise ValueError("Invalid feedback category")
        data[field] = sorted(set(values))
    ratings = data["ratings"]
    if not isinstance(ratings, dict) or set(ratings) != set(RATINGS) or any(type(v) is not int or not 1 <= v <= 5 for v in ratings.values()):
        raise ValueError("Invalid ratings")
    return data

def summarize_feedback(records):
    n = len(records)
    ratings = {k: mean([r["ratings"][k] for r in records]) if n else None for k in RATINGS}
    tasks = Counter(t for r in records for t in set(r["tasks"]))
    issues = Counter(t for r in records for t in set(r["issues"]) if t != "No issue")
    profiles = Counter(r["profile"] for r in records)
    priorities = {"Possible data error":"P0", "Broken feature":"P0", "Slow loading":"P1",
                  "Hard to navigate":"P1", "Missing information":"P1", "Confusing terminology":"P1"}
    backlog = sorted([{"Issue":k,"Reports":v,"Priority":priorities[k]} for k,v in issues.items()],
                     key=lambda r:(r["Priority"],-r["Reports"],r["Issue"]))
    return {"responses":n, "ratings":ratings, "overall":mean(ratings.values()) if n else None,
            "tasks":dict(tasks), "issues":dict(issues), "profiles":dict(profiles), "backlog":backlog}

def main():
    import pandas as pd
    import streamlit as st
    st.set_page_config(page_title="EquityLens Founder Dashboard", layout="wide")
    st.title("EquityLens | Founder feedback dashboard")
    st.caption("Run locally only. Upload voluntarily shared JSON exports. No data is sent to a database or written to disk by this tool.")
    files = st.file_uploader("Beta feedback exports", type=["json"], accept_multiple_files=True)
    records, rejected, duplicates = [], 0, 0
    seen = set()
    for file in files:
        try:
            record = parse_feedback(file.getvalue())
            fingerprint = json.dumps(record, sort_keys=True)
            if fingerprint in seen:
                duplicates += 1
                continue
            seen.add(fingerprint)
            records.append(record)
        except (ValueError, TypeError, KeyError, UnicodeError):
            rejected += 1
    if rejected or duplicates:
        st.caption(f"Rejected files: {rejected}. Identical responses excluded: {duplicates}. Two genuine identical submissions may be counted once.")
    if not records:
        st.info("Upload valid feedback files to begin. No sample data is counted as real user feedback.")
        return
    s = summarize_feedback(records)
    cols = st.columns(3)
    cols[0].metric("Accepted responses", s["responses"])
    cols[1].metric("Average rating", f"{s['overall']:.2f}/5")
    cols[2].metric("Intent to return", f"{s['ratings']['Likelihood of returning']:.2f}/5")
    st.caption("Self-reported feedback, not actual traffic, unique visitors or measured retention. Small samples are directional only.")
    st.subheader("Experience ratings")
    st.bar_chart(pd.Series(s["ratings"], name="Mean rating (1–5)"))
    st.subheader("Tools tried")
    st.bar_chart(pd.Series({k:s["tasks"].get(k,0) for k in TASKS}, name="Respondents"))
    st.subheader("Issues and proposed backlog")
    if s["backlog"]:
        st.dataframe(pd.DataFrame(s["backlog"]), hide_index=True)
    else:
        st.info("No issues reported in accepted responses.")
    st.subheader("Respondent profiles")
    st.dataframe(pd.DataFrame(list(s["profiles"].items()), columns=["Profile","Responses"]), hide_index=True)
    st.download_button("Export aggregate summary", json.dumps(s, indent=2), "equitylens_beta_summary.json", "application/json")
    st.caption("Review aggregate data before sharing with mentors. Small groups may still be identifiable through context.")

if __name__ == "__main__":
    main()
