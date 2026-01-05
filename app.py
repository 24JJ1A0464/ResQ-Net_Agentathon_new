import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import time
import os

st.set_page_config(page_title="ResQ-Net Operations", layout="wide")

# --- AUTO-REFRESH LOGIC ---
# This forces the page to reload every 10 seconds to check for new agent updates
if 'last_update' not in st.session_state:
    st.session_state.last_update = time.time()

# Check for the "Database" file
DB_FILE = "live_incidents.csv"

def load_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    else:
        # Fallback if agent hasn't run yet
        return pd.DataFrame({
            'ID': [101],
            'Type': ['System'],
            'Title': ['Waiting for Agent...'],
            'Latitude': [17.3850],
            'Longitude': [78.4867],
            'Status': [False],
            'Location': ['Hyderabad'] # <--- Added this to prevent KeyError
        })

# Load the latest data from the CSV
st.session_state.incident_data = load_data()

st.title("ResQ-Net Live Operations 🚁")
st.caption("🔴 CONNECTED TO LIVE AUTONOMOUS AGENT")

# ... [KEEP THE REST OF YOUR UI CODE BELOW: COLUMNS, MAP, ETC.] ...
# 3. LAYOUT: Columns
col1, col2 = st.columns([1, 2], gap="medium")

# --- LEFT: INCIDENT LIST ---
with col1:
    st.subheader("📝 Incident Log")
    edited_df = st.data_editor(
        st.session_state.incident_data,
        column_config={
            "Status": st.column_config.CheckboxColumn("Done?", default=False),
            "Latitude": None, "Longitude": None,
            "ID": st.column_config.NumberColumn("ID", width="small")
        },
        disabled=["ID", "Type", "Location"],
        hide_index=True,
        use_container_width=True
    )
    st.session_state.incident_data = edited_df

    # Statistics
    active_incidents = edited_df[edited_df['Status'] == False]
    st.metric("⚠️ Active Emergencies", len(active_incidents))

# --- RIGHT: MAP ---
with col2:
    st.subheader("📍 Live Geospatial View")
    
    # Dynamic Map Center
    if not active_incidents.empty:
        center_lat = active_incidents['Latitude'].mean()
        center_lon = active_incidents['Longitude'].mean()
        zoom = 12
    else:
        center_lat, center_lon, zoom = 17.3850, 78.4867, 12

    m = folium.Map(location=[center_lat, center_lon], zoom_start=zoom)

    # Plot Markers
    for index, row in edited_df.iterrows():
        # Icons & Colors
        if row['Type'] == 'Fire': color, icon = 'red', 'fire'
        elif row['Type'] == 'Flood': color, icon = 'blue', 'water'
        elif row['Type'] == 'Medical': color, icon = 'green', 'heart'
        elif row['Type'] == 'Accident': color, icon = 'orange', 'car'
        else: color, icon = 'gray', 'info-sign'

        if row['Status']:
            # Resolved Style
            folium.CircleMarker(
                [row['Latitude'], row['Longitude']], radius=5, color='gray', fill=True, fill_opacity=0.2,
                popup=f"✅ RESOLVED: {row['Location']}"
            ).add_to(m)
        else:
            # Active Style
            folium.Marker(
                [row['Latitude'], row['Longitude']],
                popup=f"🚨 {row['Type']}\n📍 {row['Location']}",
                icon=folium.Icon(color=color, icon=icon, prefix='fa')
            ).add_to(m)

    st_folium(m, use_container_width=True, height=550)