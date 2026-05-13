import streamlit as st
import requests

def render():

    API = "http://127.0.0.1:8000"

    # -----------------------------
    # LOGIN REQUIRED
    # -----------------------------
    if not st.session_state.get("logged_in", False):
        st.warning("Please login to view your tickets")
        st.stop()

    st.title("🎟 My Tickets")
    st.caption(f"User: {st.session_state.username}")
    st.divider()

    # -----------------------------
    # FETCH TICKETS
    # -----------------------------
    res = requests.get(
        f"{API}/tickets/my",
        params={"user_id": st.session_state.user_id}
    )

    if res.status_code != 200:
        st.error("Failed to load tickets")
        st.stop()

    tickets = res.json()

    if not tickets:
        st.info("No tickets booked yet")
        st.stop()

    # -----------------------------
    # DISPLAY TICKETS (SUMMARY ONLY)
    # -----------------------------
    for t in tickets:
        with st.container():
            st.markdown(
                f"""
    ### Ticket #{t['id']}
    **Route:** {t['from']} → {t['to']}  
    **Fare:** ₹{t['fare']}  
    **Status:** **{t['status']}**
    """
            )

            # Cancel option only if confirmed
            if t["status"] == "CONFIRMED":
                if st.button(
                    f"❌ Cancel Ticket #{t['id']}",
                    key=f"cancel_{t['id']}",
                    use_container_width=True
                ):
                    requests.post(
                        f"{API}/tickets/cancel",
                        params={
                            "ticket_id": t["id"],
                            "user_id": st.session_state.user_id
                        }
                    )
                    st.experimental_rerun()

            st.divider()
