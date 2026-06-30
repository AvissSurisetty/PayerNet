import streamlit as st
from services.backend import get_decisions, get_audit
from components.timeline import render_timeline


def render_audit():
    st.header("Audit Trail")

    try:
        decisions = get_decisions()
    except Exception as e:
        st.error(str(e))
        return

    if not decisions:
        st.info("No cases available.")
        return

    case_options = [
        f"{case.get('case_id')} | {case.get('case_type')}"
        for case in decisions
    ]

    selected = st.selectbox("Select Case", case_options)
    selected_case_id = selected.split(" | ")[0]

    if st.button("Load Audit Trail"):
        try:
            events = get_audit(selected_case_id)
            render_timeline(events)
        except Exception as e:
            st.error(str(e))