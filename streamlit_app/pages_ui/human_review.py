import streamlit as st
from services.backend import get_decisions, submit_human_decision
from components.cards import render_case_card


def render_human_review():
    st.header("Human-in-the-Loop Review")

    try:
        decisions = get_decisions()
    except Exception as e:
        st.error(str(e))
        return

    pending_cases = [
        case for case in decisions
        if case.get("human_status") == "PENDING_REVIEW"
    ]

    if not pending_cases:
        st.success("No pending human reviews.")
        return

    case_options = [
        f"{case.get('case_id')} | {case.get('case_type')} | Risk: {case.get('final_risk')}"
        for case in pending_cases
    ]

    selected = st.selectbox("Select Pending Case", case_options)
    selected_case_id = selected.split(" | ")[0]
    selected_case = next(c for c in pending_cases if c.get("case_id") == selected_case_id)

    render_case_card(selected_case)

    st.divider()

    reviewer_name = st.text_input("Reviewer Name", "Medical Director")
    decision = st.selectbox("Decision", ["APPROVED", "REJECTED", "REVISION_REQUIRED"])
    notes = st.text_area("Reviewer Notes")

    if st.button("Submit Human Decision"):
        payload = {
            "case_id": selected_case_id,
            "reviewer_name": reviewer_name,
            "decision": decision,
            "notes": notes,
        }

        try:
            submit_human_decision(payload)
            st.success(f"Decision submitted for {selected_case_id}.")
        except Exception as e:
            st.error(str(e))