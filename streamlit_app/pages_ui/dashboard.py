import streamlit as st
from services.backend import get_decisions


def render_dashboard():
    st.header("Executive Operations Dashboard")

    try:
        decisions = get_decisions()
    except Exception as e:
        st.error(f"Could not load dashboard: {e}")
        return

    total = len(decisions)
    prior_auths = len([d for d in decisions if d.get("case_type") == "PRIOR_AUTH"])
    claims = len([d for d in decisions if d.get("case_type") == "CLAIM"])
    pending = len([d for d in decisions if d.get("human_status") == "PENDING_REVIEW"])
    high_risk = len([d for d in decisions if d.get("final_risk") == "HIGH"])

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Total Cases", total)
    c2.metric("Prior Auths", prior_auths)
    c3.metric("Claims", claims)
    c4.metric("Pending Review", pending)
    c5.metric("High Risk", high_risk)

    st.divider()

    st.subheader("Recent Case Activity")
    if not decisions:
        st.info("No cases yet.")
    else:
        for case in decisions[:5]:
            st.write(
                f"**{case.get('case_id')}** — "
                f"{case.get('case_type')} — "
                f"Risk: **{case.get('final_risk')}** — "
                f"Human Status: **{case.get('human_status')}**"
            )