# 🚁 ResQ-Net: AI-Powered Disaster Response System

> **Agentathon 2025 Submission** | *Turning Chaos into Command*

![ResQ-Net Banner](https://via.placeholder.com/1000x300?text=ResQ-Net+Mission+Control+Dashboard)
*(Replace this link with one of your actual screenshots later)*

## 💡 The Problem
In the first "Golden Hour" of a disaster, 90% of information is chaotic and unverified. Emergency teams drown in data from social media, news, and calls, leading to slow response times.

## 🚀 The Solution
**ResQ-Net** is an autonomous AI Agent that acts as a central command loop:
1.  **Listens:** Scans Google News & Social Media for disaster keywords (Fire, Flood, Medical) in real-time.
2.  **Locates:** Uses NLP (Natural Language Processing) to extract specific locations and geocode them to exact coordinates.
3.  **Visualizes:** Plots incidents on a live interactive map for response teams.
4.  **Resolves:** Provides a "Mission Control" interface to dispatch teams and close the feedback loop.

---

## ⚡ Key Features

* **🤖 Real-Time NLP Agent:** Type natural language like *"Massive fire reported near Charminar"* and the AI automatically extracts the type (Fire) and location coordinates.
* **📡 Autonomous News Scanner:** A background Python agent (`agent.py`) watches Google News RSS feeds 24/7 for disasters in Hyderabad and updates the map automatically.
* **📍 Geospatial Intelligence:** Live Folium map with color-coded markers (Red=Fire, Blue=Flood, Green=Medical) and pulse animations for active threats.
* **🔄 Operational Feedback Loop:** Checkbox system to mark incidents as "Resolved," instantly dimming them on the map to focus resources on active threats.

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit (Python)
* **Mapping:** Folium & Leaflet.js
* **AI/NLP:** Geopy (Nominatim Geocoders), Regex Pattern Matching
* **Data Pipeline:** Feedparser (RSS), Pandas
* **Deployment:** Streamlit Cloud

---

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/resq-net-live.git](https://github.com/your-username/resq-net-live.git)
    cd resq-net-live
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

---

## 🎮 How to Run (Demo Modes)

### Mode 1: The "Mission Control" Dashboard (Manual/NLP Demo)
*Best for live presentation and testing specific scenarios.*

1.  Run the app:
    ```bash
    streamlit run app.py
    ```
2.  Use the **Sidebar** to simulate alerts:
    * **Type:** "Severe flooding at Hitech City" -> Click **Analyze & Dispatch**.
    * **Result:** The AI plots a Blue marker at Hitech City.

### Mode 2: The Fully Autonomous System
*Best for showing "Real-Time" background surveillance.*

1.  **Terminal 1 (The Brain):** Run the background listener.
    ```bash
    python agent.py
    ```
    *It will print: `📡 Agent scanning news feeds...`*

2.  **Terminal 2 (The Face):** Run the dashboard.
    ```bash
    streamlit run app.py
    ```
    *The dashboard will now auto-refresh every few seconds to show whatever the Agent finds in the news.*

---

## 📸 Screenshots

| Active Emergency View | Resolved Incident View |
|:---:|:---:|
| ![Active](https://via.placeholder.com/400x200?text=Active+Map) | ![Resolved](https://via.placeholder.com/400x200?text=Resolved+State) |

---

## 🔮 Future Roadmap

* **Drone Integration:** Auto-dispatch drones to coordinates for aerial verification.
* **Offline Mesh Network:** Enable LoRaWAN communication for areas with no internet.
* **Computer Vision:** Integrate YOLOv8 to detect fire/floods from CCTV feeds automatically.

---

### 👨‍💻 Team GDG-376
Built for **Agentathon 2025**.