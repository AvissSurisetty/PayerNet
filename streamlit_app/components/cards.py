import streamlit as st


def render_case_card(case: dict):
    with st.container(border=True):
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Case ID", case.get("case_id", "N/A"))
        col2.metric("Case Type", case.get("case_type", "N/A"))
        col3.metric("Risk", case.get("final_risk", "N/A"))
        col4.metric("Human Status", case.get("human_status", "N/A"))

        st.markdown("### AI Recommendation")
        st.write(case.get("ai_recommendation", "No recommendation available."))

        eligibility = case.get("eligibility_result") or {}
        provider = case.get("provider_result") or {}
        priorauth = case.get("priorauth_result") or {}
        claims = case.get("claims_result") or {}
        fraud = case.get("fraud_result") or {}

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown("#### Eligibility")
            st.write(f"Status: **{eligibility.get('status', 'N/A')}**")
            st.write(f"Plan: **{eligibility.get('plan_type', 'N/A')}**")
            st.write(f"Region: **{eligibility.get('region', 'N/A')}**")

        with c2:
            st.markdown("#### Provider")
            st.write(f"Network: **{provider.get('network_status', 'N/A')}**")
            st.write(f"Name: **{provider.get('provider_name', 'N/A')}**")
            st.write(f"Specialty: **{provider.get('specialty', 'N/A')}**")

        with c3:
            st.markdown("#### Fraud / Waste / Abuse")
            st.write(f"Risk Score: **{fraud.get('risk_score', 'N/A')}**")
            st.write(f"Risk Level: **{fraud.get('risk_level', 'N/A')}**")
            st.write(f"Reasons: {', '.join(fraud.get('reasons', [])) or 'None'}")

        if priorauth:
            st.markdown("#### Prior Authorization Result")
            st.success(f"Recommendation: {priorauth.get('recommendation', 'N/A')}")
            st.write(f"Reason: {priorauth.get('reason', 'N/A')}")

        if claims:
            st.markdown("#### Claim Result")
            st.info(f"Decision: {claims.get('decision', 'N/A')}")
            st.write(f"Reason: {claims.get('reason', 'N/A')}")
            st.write(f"Allowed Amount: ${claims.get('allowed_amount', 0):,.2f}")