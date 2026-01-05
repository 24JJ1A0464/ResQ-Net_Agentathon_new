import json
import random
import time

# --- HACKATHON TRICK: PRE-DEFINED LOCATIONS ---
# In a real app, you use Google Maps API.
# In a hackathon, you hardcode the demo locations to make it look perfect.
KNOWN_LOCATIONS = {
    "jntuh": {"lat": 17.4933, "lon": 78.3914},
    "cbit":  {"lat": 17.3923, "lon": 78.3190},
    "charminar": {"lat": 17.3616, "lon": 78.4747},
    "hitech city": {"lat": 17.4435, "lon": 78.3772},
    "airport": {"lat": 17.2403, "lon": 78.4294},
}

def ai_analyze_report(report_text):
    report_lower = report_text.lower()
    
    # 1. EXPANDED THREAT DETECTION
    danger_words = [
        'fire', 'blood', 'collapse', 'trapped', 'explosion', 'gun', 
        'cyclone', 'flood', 'earthquake', 'tsunami', 'gas leak', 'drowning'
    ]
    
    is_emergency = any(word in report_lower for word in danger_words)
    
    if is_emergency:
        reasoning = f"CRITICAL: Detected danger keywords in '{report_text}'. High Priority."
    else:
        reasoning = "ROUTINE: No immediate threat keywords detected."
        
    # 2. LOCATION EXTRACTION
    # Default to a random spot near Hyderabad if no location found
    detected_lat = 17.44 + random.uniform(-0.05, 0.05)
    detected_lon = 78.34 + random.uniform(-0.05, 0.05)
    location_name = "Unknown Location (Approx)"

    # Check if any known place is mentioned in the text
    for place, coords in KNOWN_LOCATIONS.items():
        if place in report_lower:
            detected_lat = coords['lat']
            detected_lon = coords['lon']
            location_name = place.upper() # Capitalize for display
            break # Stop looking after finding the first one

    return is_emergency, reasoning, detected_lat, detected_lon, location_name

# --- MAIN LOOP ---
print("🤖 RESQ-NET INTELLIGENT AGENT ACTIVE...")
print(f"Tracking known locations: {list(KNOWN_LOCATIONS.keys())}")

while True:
    user_report = input("\n📝 Enter Incident Report: ")
    
    print("Thinking...", end="", flush=True)
    time.sleep(1) 
    
    # Analyze now returns coordinates too!
    is_critical, logic, lat, lon, loc_name = ai_analyze_report(user_report)
    
    new_incident = {
        "id": random.randint(1000, 9999),
        "location": loc_name, 
        "latitude": lat,
        "longitude": lon,
        "description": user_report,
        "ai_analysis": {
            "is_emergency": is_critical,
            "reasoning": logic
        }
    }
    
    # Load -> Add -> Save
    try:
        with open('agent_dashboard_data.json', 'r') as f:
            data = json.load(f)
    except:
        data = []
        
    data.append(new_incident)
    
    with open('agent_dashboard_data.json', 'w') as f:
        json.dump(data, f, indent=2)
        
    print(f"\n✅ PROCESSED: {'🔴 CRITICAL' if is_critical else '🟢 SAFE'} at {loc_name}")