import streamlit as st
import requests
from streamlit_folium import st_folium
import folium
from pages import Route_Finder, My_Tickets, Login, Bus_Routes

API = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="RouteX - Mangalore Bus App",
    layout="wide"
)

st.markdown("<h1 style='text-align: center;'>Welcome to RouteX</h1>", unsafe_allow_html=True)


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "booking_data" not in st.session_state:
    st.session_state.booking_data = None




pg = st.navigation([
    st.Page(
        Route_Finder.render,
        title="Route Finder",
        icon="🚌",
        url_path="route_finder",
        default=True
    ),
    st.Page(
        Bus_Routes.render,
        title="Bus Routes",
        icon="🗺️",
        url_path="bus_routes"
    ),
    st.Page(
        My_Tickets.render,
        title="My Tickets",
        icon="🎟️",
        url_path="my_tickets"
    ),
    st.Page(
        Login.render,
        title="Login",
        icon="🔐",
        url_path="login"
    ),
])

pg.run()
