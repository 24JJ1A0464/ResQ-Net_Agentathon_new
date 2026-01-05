import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import os
import threading
import time

# --- (Keep your existing imports: genai, feedparser, etc.) ---

# 🟢 SECURELY LOAD API KEY FROM STREAMLIT SECRETS
# In local development, this looks for .streamlit/secrets.toml
# In the cloud, it looks for the Secrets you paste into the dashboard
GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=GOOGLE_API_KEY)

st.set_page_config(page_title="ResQ-Net Live Agent", layout="wide")
st.title("📡 ResQ-Net: AI Emergency Monitor")

# --- (Keep your existing analyze_with_gemini and fetch_updates functions) ---

# Trigger the background agent
if "agent_running" not in st.session_state:
    st.session_state.agent_running = True
    # Start your agent's loop in a background thread
    threading.Thread(target=fetch_updates, daemon=True).start()

# --- UI SECTION ---
st.subheader(f"Live Incidents in {CITY}")
if os.path.exists(DB_FILE):
    df = pd.read_csv(DB_FILE)
    
    # Show Map
    m = folium.Map(location=[17.3850, 78.4867], zoom_start=12)
    # ... (Add your marker loop here)
    st_folium(m, width=1200, height=500)
    
    # Show Table
    st.dataframe(df.sort_values(by="Time", ascending=False))
else:
    st.info("Agent is scanning for news... please wait a moment.")

# Auto-refresh the UI every 60 seconds
time.sleep(60)
st.rerun()