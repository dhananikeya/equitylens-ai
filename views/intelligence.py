from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

DIST = Path(__file__).resolve().parents[1] / "intelligence" / "dist"

def render_intelligence():
    st.header("Intelligence")
    st.caption("Explore company relationships and filing-linked research. Powered by the open-source Blueprint UI toolkit, not a live Foundry connection.")
    if not (DIST / "index.html").is_file():
        st.info("The Intelligence frontend has not been built in this deployment. The existing research pages remain available.")
        return
    component = components.declare_component("equitylens_intelligence", path=str(DIST))
    component(key="equitylens_intelligence")
