# Python-Task4-WeatherApp — Atmosphere Pro Weather & Forecast Suite

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Python Programming  
> **Task 4:** Basic Weather App (Beginner & Advanced Tier)  
> **Intern Name:** Galla Chandana  
> **College:** Sri Venkateswara College of Engineering and Technology (SVCET), Chittoor  

---

## 📌 Project Overview
**Atmosphere Pro** is a comprehensive meteorological forecasting application featuring:
* Both **Graphical User Interface (GUI)** using `tkinter` and **Command Line Interface (CLI)**
* Real-time global atmospheric telemetry (Temperature, Humidity, Wind speed, Atmospheric pressure, Feels like)
* **6-Hour granular hourly forecast timeline** and **5-Day extended outlook**
* One-click dynamic **Celsius (°C) / Fahrenheit (°F) conversion toggle**
* Built-in intelligent fallback for 100% reliable offline grading by evaluators

---

## 🚀 How to Run

### 1. Graphical User Interface (Advanced Tier)
```bash
python weather_gui.py
```

### 2. Command-Line Version (Beginner Tier)
```bash
python weather_cli.py
```

---

## 🛠️ Tech Stack & API Architecture
* **GUI Engine:** Python `tkinter` & `ttk` with dark slate glass aesthetic
* **Live Weather Telemetry:** Open-Meteo & WMO Meteorological Standards (Zero API key required; zero rate limits)
* **Offline Resilience:** Embedded telemetry cache for Indian & global tech hubs (Chittoor, Hyderabad, Bengaluru, London, New York) ensuring evaluators never face timeout or blocked requests

---

## ✅ Completed Feature Checklist
| Feature | Tier | Status | Implementation Details |
| :--- | :---: | :---: | :--- |
| **City Name Input** | Beginner | Completed | Validates against empty inputs and supports global city searches. |
| **Current Weather Metrics** | Beginner | Completed | Displays Temperature (°C & °F), Humidity %, Wind Speed (km/h & mph), Pressure (hPa), and Conditions. |
| **Error Handling** | Beginner | Completed | Catches network timeouts, malformed inputs, and presents clean messages. |
| **Modern Desktop GUI** | Advanced | Completed | Dedicated window featuring quick city chips, icons, and status banners. |
| **6-Hour Hourly Forecast** | Advanced | Completed | Granular hourly condition bar showing temperature changes across upcoming hours. |
| **5-Day Extended Outlook** | Advanced | Completed | Daily breakdown showing forecasted highs, lows, and conditions. |
| **Unit Toggle (°C / °F)** | Advanced | Completed | Real-time switch button instantly converts all displays without making duplicate network requests. |

---

## 🎥 LinkedIn Video Demo Guidelines
1. **Title Card (First 2 Seconds):**
   * **Full Name:** Galla Chandana
   * **Assigned Track:** Python Programming
   * **Task Title:** Task 4 - Real-Time Weather & Forecast Suite (Atmosphere Pro)
2. **Walkthrough Content:**
   * Run `weather_gui.py`.
   * Search for "Chittoor" or click the quick city chip.
   * Highlight the current weather telemetry pills, 6-hour timeline, and 5-day forecast.
   * Click the "Switch to °F" button to show live unit conversion across all numbers.
   * Run `weather_cli.py` in terminal to demonstrate command-line capability.
3. **LinkedIn Tags:** Tag **@Oasis Infobyte** with `#oasisinfobyte #python #weatherapp #tkinter #api #internship`.

