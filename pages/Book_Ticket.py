import streamlit as st
import requests

if not st.session_state.logged_in:
    st.warning("Please login to book a ticket")
    st.switch_page("pages/Login.py")
    st.stop()


# Ensure route data exists
if "booking_data" not in st.session_state:
    st.warning("No booking selected")
    st.stop()

API = "http://127.0.0.1:8000"

data = st.session_state.booking_data

st.title("🎟 Confirm Ticket Booking")

st.markdown(
    f"""
### 🚌 Bus: {data['bus']}
**From:** {data['source']}  
**To:** {data['destination']}  
**Fare:** ₹{data['fare']}
"""
)

st.divider()

if st.button("✅ Confirm Booking", use_container_width=True):
    payload = {
        "user_id": st.session_state.user_id,
        "bus": data["bus"],
        "source": data["source"],
        "destination": data["destination"],
        "fare": data["fare"]
    }

    r = requests.post(f"{API}/tickets/create", json=payload)

    if r.status_code == 200:
        st.success("🎉 Ticket booked successfully!")
        st.switch_page("pages/2_My_Tickets.py")
    else:
        st.error("Booking failed")
