import streamlit as st

from pages_ui.dashboard import render_dashboard
from pages_ui.prior_auth import render_prior_auth
from pages_ui.claims import render_claims
from pages_ui.decisions import render_decisions
from pages_ui.human_review import render_human_review
from pages_ui.audit import render_audit

st.set_page_config(page_title="PayerNet AI", layout="wide")

st.title("PayerNet AI")
st.caption("MCP-Based Autonomous Healthcare Insurance Operations Platform")

if "latest_case_id" not in st.session_state:
    st.session_state.latest_case_id = None

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Prior Authorization",
        "Claim Processing",
        "Decisions",
        "Human Review",
        "Audit Trail",
    ],
)

if menu == "Dashboard":
    render_dashboard()
elif menu == "Prior Authorization":
    render_prior_auth()
elif menu == "Claim Processing":
    render_claims()
elif menu == "Decisions":
    render_decisions()
elif menu == "Human Review":
    render_human_review()
elif menu == "Audit Trail":
    render_audit()