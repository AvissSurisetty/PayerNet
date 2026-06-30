import streamlit as st


def render_timeline(events: list):
    if not events:
        st.info("No audit events found.")
        return

    for event in events:
        with st.container(border=True):
            st.markdown(f"### {event.get('action', 'Unknown Action')}")
            st.caption(event.get("created_at", "No timestamp"))
            st.json(event.get("details", {}))