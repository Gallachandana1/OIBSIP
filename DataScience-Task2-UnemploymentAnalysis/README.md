# Oasis Infobyte - Data Science Internship (OIBSIP)
## Task 2: Unemployment Analysis with Python

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![Pandas](https://img.shields.io/badge/pandas-2.3.3-darkgreen.svg)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

---

### 📌 Project Overview
This project presents an extensive Exploratory Data Analysis (EDA) of the Unemployment Rate across Indian States during 2019–2020. Special emphasis is placed on quantifying the severe socio-economic impact of the COVID-19 nationwide lockdown implemented in late March 2020, evaluating rural vs. urban resilience, and mapping the subsequent economic recovery.

- **Intern Name:** Galla Chandana
- **Assigned Track:** Data Science
- **Task Title:** Unemployment Analysis with Python
- **Batch:** Oasis Infobyte Summer Internship Program (OIBSIP)
- **GitHub Repository:** [https://github.com/Gallachandana1/OIBSIP](https://github.com/Gallachandana1/OIBSIP)

---

### 📋 Feature Checklist Status
- [x] Suitable dataset acquired covering monthly unemployment records in India (`Unemployment_in_India.csv`)
- [x] Data loading, shape inspection, null value check, and datetime type conversion
- [x] EDA: Region-wise average unemployment rates and month-wise national trends
- [x] Time-series line chart: Unemployment rate over time for major states (Maharashtra, Delhi, Tamil Nadu, UP, West Bengal)
- [x] Bar chart: Top 10 states with highest average unemployment rate
- [x] Correlation Heatmap: Correlation between unemployment rate, employment figures, and labour participation rate
- [x] Pre-COVID vs. Post-COVID comparative analysis (split before and after March 2020)
- [x] Rural vs. Urban geographic disparity analysis
- [x] Written observations and business takeaways for policy makers
- [x] Clean, well-commented Jupyter Notebook (`Unemployment_Analysis_with_Python.ipynb`) and standalone script (`unemployment_analysis.py`)

---

### 📈 Visualizations & Key Findings

#### 1. National Monthly Unemployment Trend (Lockdown Shock)
![National Monthly Trend](visualizations/01_national_monthly_unemployment_trend.png)
- **Pre-COVID Baseline (2019 - Feb 2020):** ~9.98% average unemployment rate across states.
- **Lockdown Peak (April 2020):** Shot up to a historic **38.31%** as non-essential commerce, construction, and transit were halted nationwide.
- **Recovery Phase (July - October 2020):** Gradual relaxation of restrictions restored business operations, pulling the average back down toward ~12.5%.

#### 2. Time-Series Trajectory of Major Indian States
![State Time Series](visualizations/02_statewise_unemployment_timeseries.png)
- Delhi and Maharashtra registered massive spikes above 45% in April-May 2020 due to dense metropolitan service economies being locked down.

#### 3. Top 10 States with Highest Average Unemployment Rate
![Top 10 States](visualizations/03_top10_states_highest_unemployment.png)
- Northern and Eastern states including Haryana, Jharkhand, Bihar, and Rajasthan exhibited the highest average rates across the observed timeframe.

#### 4. Correlation Heatmap
![Correlation Heatmap](visualizations/04_correlation_heatmap.png)
- Moderate negative correlation between Unemployment Rate and Labour Participation Rate during crisis months: discouraged worker effect prompted individuals to temporarily drop out of the active workforce.

#### 5. Pre-COVID vs. Post-COVID Structural Shift
![Pre vs Post COVID](visualizations/05_precovid_vs_postcovid_comparison.png)
- Average national unemployment rate expanded by **+9.09 percentage points** after March 2020.

#### 6. Rural vs. Urban Disparity
![Rural vs Urban](visualizations/06_rural_vs_urban_comparison.png)
- Urban regions experienced a more acute volatility spike due to daily wage labor and office closures, whereas rural economies maintained baseline continuity supported by the agricultural calendar (Rabi harvest) and MGNREGA.

---

### 🚀 How to Run

1. Clone repository:
```bash
git clone https://github.com/Gallachandana1/OIBSIP.git
cd OIBSIP/DataScience-Task2-UnemploymentAnalysis
```

2. Run Python analysis script:
```bash
python unemployment_analysis.py
```

3. Open Jupyter Notebook:
```bash
jupyter notebook Unemployment_Analysis_with_Python.ipynb
```

---

### 📹 Video Walkthrough & Title Card Instructions
As required by Oasis Infobyte guidelines:
- **First 2 seconds static title card:**
  ```text
  Full Name: Galla Chandana
  Assigned Track: Data Science
  Task Title: Unemployment Analysis with Python (Task 2)
  ```
- **Walkthrough:** Present the dataset schema, run the monthly trend charts, highlight the April 2020 COVID peak, and explain the rural vs. urban comparison.

### 💼 LinkedIn Submission Template
```text
Excited to share that I have completed Task 2: "Unemployment Analysis with Python" as part of my Data Science Internship with Oasis Infobyte! 📊🇮🇳

In this project, I performed an in-depth exploratory data analysis examining regional and temporal trends in Indian unemployment rates during 2019-2020. The study reveals how the nationwide lockdown in April 2020 created a spike from ~9.98% to 38.31%, with notable differences between urban and rural labor markets.

GitHub Repository: https://github.com/Gallachandana1/OIBSIP

Special thanks to Oasis Infobyte for this practical internship experience!

#oasisinfobyte #datascience #dataanalytics #python #covid19 #unemploymentanalysis #internship #pandas
```

