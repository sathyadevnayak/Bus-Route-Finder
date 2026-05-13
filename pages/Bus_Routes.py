import streamlit as st
import requests

def render():
    API = "http://127.0.0.1:8000"

    st.title("🗺️ Local Bus Routes")
    st.caption("Complete list of all bus routes")

    st.divider()

    res = requests.get(f"{API}/routes/all")

    if res.status_code != 200:
        st.error("Failed to load bus routes")
        st.stop()

    routes = res.json()

    if not routes:
        st.info("No routes available")
    else:
        for r in routes:
            bus_no = r["bus_number"]
            stops = r["stops"]

            with st.expander(f"🚌 Bus {bus_no}"):
                st.markdown(
                    f"""
    **Start:** {stops[0]}  
    **End:** {stops[-1]}  

    **Stops ({len(stops)}):**
    """
                )

                st.write(" → ".join(stops))
