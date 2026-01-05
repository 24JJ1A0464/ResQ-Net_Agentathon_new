import pandas as pd
import time
import os

DB_FILE = "live_incidents.csv"

# Simulate a "Breaking News" entry
print("📡 Simulating incoming news alert...")

new_row = pd.DataFrame({
    "ID": [999],
    "Type": ["Fire"],
    "Title": ["BREAKING: Major fire breakout reported at Secunderabad Station"],
    "Latitude": [17.4399],
    "Longitude": [78.5000],
    "Status": [False],
    "Time": [time.strftime("%H:%M:%S")],
    "Location": ["Secunderabad"]
})

# Append to the database file
if os.path.exists(DB_FILE):
    df = pd.read_csv(DB_FILE)
    df = pd.concat([df, new_row], ignore_index=True)
else:
    df = new_row

df.to_csv(DB_FILE, index=False)
print("✅ ALERT INJECTED! Check your dashboard now.")