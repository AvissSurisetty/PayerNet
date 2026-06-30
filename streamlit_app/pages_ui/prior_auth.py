import uuid
import streamlit as st
from services.backend import submit_prior_auth
from components.cards import render_case_card


def render_prior_auth():
    st.header("Prior Authorization Review")

    auth_id = st.text_input(
        "Auth ID",
        value=f"AUTH-{uuid.uuid4().hex[:8].upper()}",
    )

    member_id = st.text_input("Member ID", "M001")
    provider_id = st.text_input("Provider ID", "P001")
    procedure_code = st.text_input("Procedure Code", "MRI001")
    diagnosis_code = st.text_input("Diagnosis Code", "LBP")

    clinical_summary = st.text_area(
        "Clinical Summary",
        "Patient has lower back pain. Physical therapy completed for 6 weeks with no improvement.",
        height=120,
    )

    if st.button("Run Prior Auth Workflow"):
        payload = {
            "auth_id": auth_id,
            "member_id": member_id,
            "provider_id": provider_id,
            "procedure_code": procedure_code,
            "diagnosis_code": diagnosis_code,
            "clinical_summary": clinical_summary,
        }

        try:
            result = submit_prior_auth(payload)
            st.session_state.latest_case_id = auth_id
            st.success("Prior authorization workflow completed.")
            render_case_card(result)
        except Exception as e:
            st.error(str(e))