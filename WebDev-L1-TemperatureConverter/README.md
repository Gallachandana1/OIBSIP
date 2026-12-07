# WebDev-L1-TemperatureConverter — ThermoConvert Pro

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Web Development & Designing  
> **Level:** Level 1  
> **Task 3:** Temperature Converter Website  
> **Intern Name:** Galla Chandana  
> **College:** Sri Venkateswara College of Engineering and Technology (SVCET), Chittoor  

---

## 📌 Project Overview
**ThermoConvert Pro** is an interactive, thermodynamic temperature conversion application capable of converting between **Celsius, Fahrenheit, Kelvin, and Rankine** scales with real-time input validation, scientific absolute zero constraint detection, mathematical derivation breakdown, and conversion logging.

---

## 🚀 Live Demo & Preview
* **Open Locally:** Open [`index.html`](index.html) in any modern browser.
* **Live GitHub Pages URL:** `https://gallachandana1.github.io/OIBSIP/WebDev-L1-TemperatureConverter/`

---

## 🛠️ Tech Stack
* **HTML5:** Semantic form inputs, accessible radio labels, ARIA role alerts
* **CSS3:** Modern CSS variables, glassmorphism card surfaces, responsive grid, active source highlighting
* **Vanilla JavaScript:** Real-time regex validation, floating-point precision formatting, state management, event listeners (zero external dependencies)

---

## ✅ Completed Feature Checklist
| Required Feature | Status | Implementation Details |
| :--- | :---: | :--- |
| **Numeric Input Field** | Completed | Clean input field with clear button; validates against non-numeric entries, symbols, and empty states. |
| **Input Unit Selector** | Completed | Interactive radio unit pills for Celsius (°C), Fahrenheit (°F), and Kelvin (K). |
| **Simultaneous Output** | Completed | Converts and displays values across **all 4 scales** (Celsius, Fahrenheit, Kelvin, and Rankine) in dedicated metric cards. |
| **Convert Trigger** | Completed | Operates via dedicated "Convert Temperature" button, Enter key press, or unit radio change. |
| **Edge Case Handling** | Completed | Explicit physics validation: flags temperatures below **Absolute Zero** (−273.15°C / −459.67°F / 0 K) with warning banner. |
| **Formula Breakdown** | Completed | Live breakdown card printing the exact mathematical derivation used for the calculation. |
| **Quick Presets** | Completed | One-click buttons for Water Freezing (0°C), Room Temp (25°C), Body Temp (37°C), and Boiling (100°C). |
| **History Log** | Completed | Tracks the last 5 conversions with timestamps and provides a clear log action. |
| **Clean Centered UI** | Completed | Centered layout with balanced typography, glowing focus states, and mobile breakpoints. |

---

## 📐 Mathematical Formulas Implemented
* **Celsius to Fahrenheit:** $F = (C \times \frac{9}{5}) + 32$
* **Celsius to Kelvin:** $K = C + 273.15$
* **Celsius to Rankine:** $R = (C + 273.15) \times \frac{9}{5}$
* **Fahrenheit to Celsius:** $C = (F - 32) \times \frac{5}{9}$
* **Kelvin to Celsius:** $C = K - 273.15$

---

## 🎥 LinkedIn Video Demo Guidelines
1. **Title Card (First 2 Seconds):**
   * **Full Name:** Galla Chandana
   * **Assigned Track:** Web Development & Designing
   * **Task Title:** Level 1 - Task 3: Interactive Temperature Converter (ThermoConvert Pro)
2. **Walkthrough Content:**
   * Enter positive and negative temperatures (e.g., `37` °C, `98.6` °F).
   * Demonstrate edge-case handling by typing `-300` °C to trigger the **Absolute Zero** warning banner.
   * Demonstrate input validation by typing invalid letters or special symbols to show error rejection.
   * Click the quick presets (Water Freezing, Room Temp, Boiling) and review the conversion history log.
3. **LinkedIn Tags:** Tag **@Oasis Infobyte** with `#oasisinfobyte #webdevelopment #javascript #html5 #css3 #internship`.

---

## 📂 Directory Structure
```
OIBSIP/WebDev-L1-TemperatureConverter/
├── index.html        # Interactive converter application interface
├── style.css         # Glassmorphism styling & responsive layout
├── script.js         # Core thermodynamic conversion & validation logic
└── README.md         # Comprehensive project documentation
```

