import streamlit as st
import requests
import folium
from streamlit_folium import st_folium

def render():
    API = "http://127.0.0.1:8000"

    st.title("🚌 Route Finder")
    st.caption("Find the best bus route in the city")

    st.divider()

    # -------------------------------------------------
    # Helper: merge consecutive steps with same bus
    # -------------------------------------------------
    def merge_steps(steps):
        if not steps:
            return []

        merged = []
        current = {
            "bus": steps[0]["bus"],
            "from": steps[0]["from"],
            "to": steps[0]["to"]
        }

        for step in steps[1:]:
            if step["bus"] == current["bus"]:
                current["to"] = step["to"]
            else:
                merged.append(current)
                current = {
                    "bus": step["bus"],
                    "from": step["from"],
                    "to": step["to"]
                }

        merged.append(current)
        return merged


    # -------------------------------------------------
    # Helper: check forward / return trip
    # -------------------------------------------------
    def bus_runs_between(stops, source, destination):
        if source in stops and destination in stops:
            s = stops.index(source)
            d = stops.index(destination)
            if s < d:
                return "forward"
            elif s > d:
                return "reverse"
        return None


    # -------------------------------------------------
    # Load stops for dropdowns
    # -------------------------------------------------
    stops_res = requests.get(f"{API}/stops/coords")

    if stops_res.status_code != 200:
        st.error("Failed to load stops")
        st.stop()

    stops_data = stops_res.json()
    stop_names = sorted([s["name"] for s in stops_data])
    stop_names.insert(0, "Select stop")

    # -------------------------------------------------
    # Inputs
    # -------------------------------------------------
    col1, col2 = st.columns(2)

    with col1:
        source = st.selectbox("Source stop", stop_names, index=0)

    with col2:
        destination = st.selectbox("Destination stop", stop_names, index=0)

    # -------------------------------------------------
    # Session init
    # -------------------------------------------------
    if "route_data" not in st.session_state:
        st.session_state.route_data = None

    # -------------------------------------------------
    # Find Route
    # -------------------------------------------------
    if st.button("Find Route", use_container_width=True):
        if source == "Select stop" or destination == "Select stop":
            st.warning("Please select both source and destination")
            st.session_state.route_data = None

        elif source == destination:
            st.warning("Source and destination cannot be the same")
            st.session_state.route_data = None

        else:
            response = requests.get(
                f"{API}/routes/graph",
                params={"source": source, "destination": destination}
            )

            if response.status_code == 200:
                st.session_state.route_data = response.json()
            else:
                st.session_state.route_data = None
                st.error("No route found")

    # -------------------------------------------------
    # Show Route Result
    # -------------------------------------------------
    if st.session_state.route_data:
        data = st.session_state.route_data

        st.success("Route found")
        st.divider()

        # -----------------------------
        # Route Instructions (merged)
        # -----------------------------
        st.subheader("📍 Route Instructions")

        if "steps" not in data or not data["steps"]:
            st.error("Route details are not available for this selection.")
            st.stop()

        merged_steps = merge_steps(data["steps"])


        for i, step in enumerate(merged_steps, start=1):
            st.markdown(
                f"""
    **{i}. Board Bus {step['bus']} at {step['from']}**  
    ➡️ Get down at **{step['to']}**
    """
            )

        # -----------------------------
        # Map
        # -----------------------------
        coords = {c["name"]: (c["lat"], c["lng"]) for c in stops_data}

        m = folium.Map(location=[12.87, 74.86], zoom_start=12)
        path = []

        for step in data["steps"]:
            if step["from"] in coords:
                path.append(coords[step["from"]])

        last_stop = data["steps"][-1]["to"]
        if last_stop in coords:
            path.append(coords[last_stop])

        if path:
            folium.PolyLine(path, color="red", weight=5).add_to(m)
            for p in path:
                folium.Marker(p).add_to(m)

        st_folium(m, height=450, use_container_width=True)

        # -------------------------------------------------
        # 🔁 Other buses (including return trips)
        # -------------------------------------------------
        st.subheader("🔁 Other buses between selected stops")

        routes_res = requests.get(f"{API}/routes/all")

        if routes_res.status_code == 200:
            all_routes = routes_res.json()
            used_buses = {step["bus"] for step in data["steps"]}

            alternatives = []

            for r in all_routes:
                direction = bus_runs_between(r["stops"], source, destination)
                if direction and r["bus_number"] not in used_buses:
                    alternatives.append((r, direction))

            if not alternatives:
                st.info("No other buses found (including return trips)")
            else:
                for r, direction in alternatives:
                    stops = r["stops"]

                    if direction == "forward":
                        s = stops.index(source)
                        d = stops.index(destination)
                        segment = stops[s:d + 1]
                    else:
                        s = stops.index(source)
                        d = stops.index(destination)
                        segment = list(reversed(stops[d:s + 1]))

                    st.markdown(
                        f"""
    **🚌 Bus {r['bus_number']}**  
    Direction: {'Direct' if direction == 'forward' else 'Return'}  
    Stops: {len(segment)}  
    {segment[0]} → {segment[-1]}
    """
                    )

        else:
            st.warning("Unable to load other buses")

        st.divider()


        # -----------------------------
        # BOOK TICKET (LOGIN ONLY HERE)
        # -----------------------------
        if st.button("🎟 Book Ticket", use_container_width=True):
            if not st.session_state.get("logged_in", False):
                st.info("Please login to book a ticket")
            else:
                r = requests.post(
                    f"{API}/tickets/create",
                    json={
                        "user_id": st.session_state.user_id,
                        "bus": data["steps"][0]["bus"],
                        "source": source,
                        "destination":  destination,
                        "fare": 25
                    }
                )

                if r.status_code == 200:
                    st.success("Ticket booked successfully!")