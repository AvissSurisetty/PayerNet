import uuid
import streamlit as st
from services.backend import submit_claim
from components.cards import render_case_card


def render_claims():
    st.header("Claim Adjudication")

    claim_id = st.text_input(
        "Claim ID",
        value=f"CLM-{uuid.uuid4().hex[:8].upper()}",
    )

    member_id = st.text_input("Member ID", "M001")
    provider_id = st.text_input("Provider ID", "P001")
    procedure_code = st.text_input("Procedure Code", "MRI001")
    diagnosis_code = st.text_input("Diagnosis Code", "LBP")
    amount = st.number_input("Claim Amount", min_value=0.0, value=1800.0)

    if st.button("Run Claim Workflow"):
        payload = {
            "claim_id": claim_id,
            "member_id": member_id,
            "provider_id": provider_id,
            "procedure_code": procedure_code,
            "diagnosis_code": diagnosis_code,
            "amount": amount,
        }

        try:
            result = submit_claim(payload)
            st.session_state.latest_case_id = claim_id
            st.success("Claim workflow completed.")
            render_case_card(result)
        except Exception as e:
            st.error(str(e))