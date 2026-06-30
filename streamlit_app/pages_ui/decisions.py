import streamlit as st
from services.backend import get_decisions
from components.cards import render_case_card


def render_decisions():
    st.header("AI Case Decisions")

    try:
        decisions = get_decisions()
    except Exception as e:
        st.error(str(e))
        return

    if not decisions:
        st.info("No decisions yet.")
        return

    case_options = [
        f"{case.get('case_id')} | {case.get('case_type')} | {case.get('human_status')}"
        for case in decisions
    ]

    selected = st.selectbox("Select Case", case_options)
    selected_case_id = selected.split(" | ")[0]

    case = next(d for d in decisions if d.get("case_id") == selected_case_id)
    render_case_card(case)