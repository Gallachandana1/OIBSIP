# Python-Task2-BMICalculator — Advanced BMI Health Analytics Suite

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Python Programming  
> **Task 2:** BMI Calculator (Beginner & Advanced Tier)  
> **Intern Name:** Galla Chandana  
> **College:** Sri Venkateswara College of Engineering and Technology (SVCET), Chittoor  

---

## 📌 Project Overview
An advanced Python-based Body Mass Index (BMI) calculator and health analytics suite featuring:
* Both **Graphical User Interface (GUI)** using `tkinter` and **Command Line Interface (CLI)**
* **Multi-user persistence** using embedded SQLite (`bmi_analytics.db`)
* **Interactive Matplotlib health trend charting** with reference health zones (Normal, Overweight, Obese)
* **Metric & Imperial measurement conversion support** (kg/cm vs. lbs/inches)
* Robust input validation with physical boundary constraints

---

## 🚀 How to Run

### 1. Graphical User Interface (Advanced Tier)
```bash
python bmi_gui.py
```

### 2. Command-Line Version (Beginner Tier)
```bash
python bmi_cli.py
```

---

## 🛠️ Tech Stack & Architecture
* **Language:** Python 3.9+
* **GUI Framework:** `tkinter` & `ttk`
* **Data Visualization:** `matplotlib` (Embedded TkAgg backend)
* **Database:** `sqlite3` (Relational schema linking users and timestamped health logs)
* **Math & Physics:** BMI Formula: $BMI = \frac{\text{weight (kg)}}{(\text{height (m)})^2}$

---

## ✅ Completed Feature Checklist
| Feature | Tier | Status | Implementation Details |
| :--- | :---: | :---: | :--- |
| **CLI Prompt & Validation** | Beginner | Completed | Prompts for weight and height with non-numeric and negative value rejection. |
| **Standard BMI Categories** | Beginner | Completed | Underweight (<18.5), Normal (18.5–24.9), Overweight (25–29.9), Obese (≥30). |
| **GUI Interface** | Advanced | Completed | Dark-themed modern Tkinter desktop dashboard. |
| **Multi-User Management** | Advanced | Completed | Dropdown selector with automatic user creation and profile switching. |
| **SQLite Data Persistence** | Advanced | Completed | Automatically saves timestamped records to `bmi_analytics.db`. |
| **Matplotlib Trend Graph** | Advanced | Completed | Plots chronological BMI progression with colored reference health bands. |
| **Dual Unit Systems** | Advanced | Completed | Toggle between Metric (kg/cm) and Imperial (lbs/inches). |

---

## 🎥 LinkedIn Video Demo Guidelines
1. **Title Card (First 2 Seconds):**
   * **Full Name:** Galla Chandana
   * **Assigned Track:** Python Programming
   * **Task Title:** Task 2 - Advanced BMI Calculator & Health Suite
2. **Walkthrough Content:**
   * Launch `bmi_gui.py`.
   * Add a user (e.g., "Chandana"), enter height/weight in Metric and click "Calculate & Save".
   * Show color-coded classification and health recommendation.
   * Add a second calculation with updated weight to showcase the dynamic Matplotlib progression line chart.
   * Briefly demonstrate `bmi_cli.py` in the terminal.
3. **LinkedIn Tags:** Tag **@Oasis Infobyte** with `#oasisinfobyte #python #tkinter #matplotlib #sqlite #internship`.

