import time
import pandas as pd
import json
import google.generativeai as genai
import os

# 1. SETUP GEMINI
GENAI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
genai.configure(api_key=GENAI_API_KEY)

model = genai.GenerativeModel('gemini-1.5-flash')

# File paths
INPUT_FILE = 'live_feed.csv' # The file your generator writes to
OUTPUT_FILE = 'agent_dashboard_data.json' # The file your UI will read

processed_indices = set()

def analyze_incident(text, location):
    """
    This is the AGENTIC part. It thinks before it acts.
    """
    prompt = f"""
    You are an Emergency Dispatch AI. Analyze this social media report.
    Report: "{text}"
    Location: "{location}"
    
    Return ONLY a JSON object with these fields:
    - is_emergency: (boolean) True if immediate threat to life/property.
    - category: (string) Fire, Flood, Medical, or Noise.
    - severity: (string) High, Medium, Low, or None.
    - reasoning: (string) A short sentence explaining WHY you made this decision.
    """
    
    try:
        response = model.generate_content(prompt)
        # Clean up code blocks if the model adds them
        clean_json = response.text.replace("```json", "").replace("```", "")
        return json.loads(clean_json)
    except Exception as e:
        print(f"AI Error: {e}")
        return {"is_emergency": False, "category": "Error", "reasoning": "AI Processing Failed"}

def main():
    print("AI Agent: ONLINE. Monitoring Stream...")
    
    while True:
        if not os.path.exists(INPUT_FILE):
            time.sleep(1)
            continue
            
        try:
            # Read only new lines (logic simplified for demo)
            df = pd.read_csv(INPUT_FILE)
            
            new_rows = []
            
            # Iterate through rows we haven't processed yet
            for index, row in df.iterrows():
                if index not in processed_indices:
                    print(f"Processing incident #{index}...")
                    
                    # --- THE AGENT THINKS ---
                    analysis = analyze_incident(row['message'], row['location_text'])
                    
                    # Combine raw data with AI Intelligence
                    enriched_data = {
                        "id": index,
                        "timestamp": row['timestamp'],
                        "original_message": row['message'],
                        "location": row['location_text'],
                        "ai_analysis": analysis # This contains the "Reasoning"
                    }
                    
                    new_rows.append(enriched_data)
                    processed_indices.add(index)
            
            # Append new AI-verified data to the JSON file for the Dashboard
            if new_rows:
                existing_data = []
                if os.path.exists(OUTPUT_FILE):
                    with open(OUTPUT_FILE, 'r') as f:
                        try:
                            existing_data = json.load(f)
                        except: pass
                
                existing_data.extend(new_rows)
                
                with open(OUTPUT_FILE, 'w') as f:
                    json.dump(existing_data, f, indent=2)
                    
                print(f"Agent: Updated Dashboard with {len(new_rows)} new insights.")
                
        except Exception as e:
            print(f"Loop Error: {e}")
            
        time.sleep(2) # Agent checks every 2 seconds

if __name__ == "__main__":
    main()