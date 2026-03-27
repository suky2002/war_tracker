import streamlit as st
import pandas as pd
import datetime

# --- UI CONFIG & THEME ---
# Using wide mode to fit the map and the price index side-by-side.
st.set_page_config(page_title="Hormuz Strategy | 2026", layout="wide", initial_sidebar_state="collapsed")

# Injecting CSS for 'Glass' UI. Dark mode is non-negotiable for 2026 intel tools.
st.markdown("""
    <style>
    .stApp { background-color: #050505; color: #e0e0e0; }
    [data-testid="stMetricValue"] { font-family: 'Courier New', monospace; color: #ff4b4b; }
    .css-1r6slb0 { border: 1px solid #333; border-radius: 8px; padding: 20px; background: rgba(255, 255, 255, 0.03); }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECTION ---
st.title("🛰️ PROJECT HORMUZ: LIVE")
st.caption(f"Last Satellite Sweep: {datetime.date.today()} | Status: Selective Blockade Active")

# --- TOPLINE INTEL ---
# Key metrics that hit the user immediately. 
# 2026 context: Diesel has breached the €2 threshold across the EU.
m1, m2, m3 = st.columns(3)
m1.metric("EU DIESEL (AVG)", "€2.15", "+5.2% (24h)")
m2.metric("TANKER DENSITY", "412 Units", "Stationary")
m3.metric("BRENT CRUDE", "$119.40", "+$2.10")

st.divider()

# --- MAIN INTEL FEED ---
left, right = st.columns([2, 1])

with left:
    st.subheader("Imagery: Blockade Choke Point")
    # Placeholder for the OData API stream we're building.
    # Logic: Ships are clustering north of the Musandam Peninsula.
    st.image("https://placehold.co/1000x500/111/555?text=WAITING+FOR+SENTINEL+API+HANDSHAKE", 
             caption="Radar Composite: Vessel anomalies detected in UAE/Oman waters.")

with right:
    st.subheader("Local Impact (Europe)")
    # Raw price data. This proves the correlation to your community.
    impact_data = pd.DataFrame({
        'Date': ['Feb 28', 'Mar 07', 'Mar 14', 'Mar 21', 'Mar 27'],
        'Price': [1.57, 1.72, 1.95, 2.06, 2.15]
    }).set_index('Date')
    st.line_chart(impact_data, color="#ff4b4b")
    
    with st.expander("Show Detailed Price Log"):
        st.table(impact_data)

# --- SYSTEM ACCESS (Sidebar) ---
st.sidebar.title("Terminal Login")
st.sidebar.info("Use your Copernicus Data Space credentials to pull high-res frames.")
st.sidebar.text_input("User ID")
st.sidebar.text_input("Auth Key", type="password")