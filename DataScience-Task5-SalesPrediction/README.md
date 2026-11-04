# Oasis Infobyte - Data Science Internship (OIBSIP)
## Task 5: Sales Prediction Using Python

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.8.0-orange.svg)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

---

### 📌 Project Overview
Forecasting sales revenue is fundamental to corporate budgeting and media strategy. This project builds and analyzes regression models to estimate product sales based on advertising expenditures across three principal media channels: **TV**, **Radio**, and **Newspaper**.

- **Intern Name:** Galla Chandana
- **Assigned Track:** Data Science
- **Task Title:** Sales Prediction Using Python
- **Batch:** Oasis Infobyte Summer Internship Program (OIBSIP)
- **GitHub Repository:** [https://github.com/Gallachandana1/OIBSIP](https://github.com/Gallachandana1/OIBSIP)

---

### 📋 Feature Checklist Status
- [x] Suitable dataset loaded (`data/Advertising.csv`)
- [x] Data loading and EDA: Null check, descriptive statistics, feature distribution inspection
- [x] Scatter plots with linear regression trendlines: Sales vs. TV, Sales vs. Radio, Sales vs. Newspaper
- [x] Correlation matrix heatmap evaluating cross-channel collinearity
- [x] Train/test split (80/20)
- [x] Linear Regression model trained as baseline
- [x] Additional models trained:
  - Polynomial Regression (Degree 2 interaction terms)
  - Ridge Regularized Regression
  - Random Forest Regressor
- [x] Model evaluation: MAE, RMSE, and $R^2$ Score
- [x] Residual diagnostic plot verifying random error distribution
- [x] Detailed business interpretation determining channel ROI and strategic media allocation
- [x] Clean, well-commented Jupyter Notebook (`Sales_Prediction_Using_Python.ipynb`) and standalone script (`sales_prediction.py`)

---

### 📊 Model Evaluation Benchmark

| Model | MAE (1000s Units) | RMSE (1000s Units) | $R^2$ Score | Performance Rank |
| :--- | :---: | :---: | :---: | :---: |
| **Polynomial Regression (Degree 2)** | **0.9666** | **1.2546** | **0.9680** | 🥇 Best Model (Captures Synergies) |
| **Linear Regression (Baseline)** | 1.0843 | 1.4031 | 0.9599 | 🥈 Solid Baseline |
| **Ridge Regression** | 1.0845 | 1.4032 | 0.9599 | 🥉 3rd |
| **Random Forest Regressor** | 1.2482 | 1.5910 | 0.9485 | 4th |

---

### 📈 Visualizations & Key Findings

#### 1. Advertising Spend & Sales Pairplot
![Pairplot](visualizations/01_advertising_pairplot.png)

#### 2. Sales vs. Individual Advertising Channels
![Channel Regplots](visualizations/02_individual_channels_vs_sales.png)
- **TV:** Demonstrates a pronounced, steady linear upward relationship with sales volume.
- **Radio:** Displays strong positive correlation with notable efficiency per dollar spent.
- **Newspaper:** Exhibits weak, scattered correlation with high dispersion, offering minimal predictive clarity.

#### 3. Correlation Matrix Heatmap
![Correlation Matrix](visualizations/03_correlation_matrix_heatmap.png)
- Correlation with Sales: TV ($r \approx 0.78$), Radio ($r \approx 0.58$), Newspaper ($r \approx 0.22$).

#### 4. Actual vs. Predicted Sales
![Actual vs Predicted](visualizations/04_actual_vs_predicted_sales.png)
- Polynomial regression tightly hugs the identity diagonal line across both low and peak sales periods.

#### 5. Residual Error Diagnostics
![Residuals Plot](visualizations/05_residuals_plot.png)
- Residual points are evenly dispersed around $y = 0$ with no funneling or heteroscedasticity patterns, confirming robust statistical validity.

#### 6. Channel Impact Coefficients (Linear Model)
![Channel Coefficients](visualizations/06_channel_impact_coefficients.png)

---

### 💼 Strategic Business Interpretation: Media Spend Allocation
1. **Radio Spend ($\beta = 0.3053$):** Delivers the highest marginal sales boost per thousand dollars spent. Radio serves as a high-frequency call-to-action reminder medium.
2. **TV Spend ($\beta = 0.0680$):** Powers the highest gross sales volume due to national brand reach and visual storytelling.
3. **Synergy Effect ($TV \times Radio$):** The Polynomial regression outperforming standard linear models ($R^2 = 0.9680$ vs. $0.9599$) confirms that running simultaneous TV and Radio campaigns produces an amplified sales lift greater than the sum of separate campaigns.
4. **Newspaper Spend ($\beta = 0.0021$):** Has negligible impact. Marketing budget should be redirected from print newspaper into TV/Radio/Digital channels.

---

### 🚀 How to Run

1. Clone repository:
```bash
git clone https://github.com/Gallachandana1/OIBSIP.git
cd OIBSIP/DataScience-Task5-SalesPrediction
```

2. Run Python script:
```bash
python sales_prediction.py
```

3. Open Jupyter Notebook:
```bash
jupyter notebook Sales_Prediction_Using_Python.ipynb
```

---

### 📹 Video Walkthrough & Title Card Instructions
As required by Oasis Infobyte guidelines:
- **First 2 seconds static title card:**
  ```text
  Full Name: Galla Chandana
  Assigned Track: Data Science
  Task Title: Sales Prediction Using Python (Task 5)
  ```
- **Walkthrough:** Show the advertising scatter plots, run the model benchmark comparison, explain channel coefficients, and display actual vs. predicted sales.

### 💼 LinkedIn Submission Template
```text
I am excited to share that I have completed Task 5: "Sales Prediction Using Python" as part of the Data Science Internship at Oasis Infobyte! 📈📺📻

In this project, I evaluated product sales response to advertising expenditures across TV, Radio, and Newspaper channels. By implementing Polynomial Regression with interaction features, the model achieved an R² score of 0.9680. The findings highlight the significant synergy between TV and Radio campaigns, while recommending the reduction of low-performing print newspaper budgets.

GitHub Repository: https://github.com/Gallachandana1/OIBSIP

Thank you Oasis Infobyte for this comprehensive learning experience!

#oasisinfobyte #datascience #machinelearning #python #salesprediction #linearregression #marketinganalytics #internship
```

