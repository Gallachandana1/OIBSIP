# Oasis Infobyte - Data Science Internship (OIBSIP)
## Task 3: Car Price Prediction with Machine Learning

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.8.0-orange.svg)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

---

### 📌 Project Overview
Used vehicle valuation is heavily dictated by non-linear factors including initial showroom sticker price, cumulative vehicle age, distance travelled, powertrain fuel type, transmission type, and brand tier. This project builds and evaluates machine learning regression models to predict used vehicle selling prices with high precision.

- **Intern Name:** Galla Chandana
- **Assigned Track:** Data Science
- **Task Title:** Car Price Prediction with Machine Learning
- **Batch:** Oasis Infobyte Summer Internship Program (OIBSIP)
- **GitHub Repository:** [https://github.com/Gallachandana1/OIBSIP](https://github.com/Gallachandana1/OIBSIP)

---

### 📋 Feature Checklist Status
- [x] Download / build suitable CarDekho Vehicle dataset (`data/car_data.csv`)
- [x] Data cleaning: Deduplication, null value audit, and categorical text normalization
- [x] Feature engineering:
  - Calculated `Car_Age` (current year - manufacture year)
  - Extracted automotive `Brand` from vehicle model name
- [x] EDA Visualizations:
  - Distribution of selling prices
  - Selling price vs. fuel type
  - Depreciation trend (price vs. vehicle age)
  - Feature correlation matrix heatmap
- [x] One-Hot Encoding for categorical features (`Fuel_Type`, `Seller_Type`, `Transmission`, `Brand`)
- [x] Train/test split (80/20)
- [x] Trained 4 regression models:
  1. Linear Regression
  2. Ridge Regularized Regression
  3. Random Forest Regressor
  4. Gradient Boosting Regressor
- [x] Evaluated using MAE, RMSE, and $R^2$ Score
- [x] Feature importance analysis and actual vs. predicted diagnostics
- [x] Clean, well-commented Jupyter Notebook (`Car_Price_Prediction.ipynb`) and standalone script (`car_price_prediction.py`)

---

### 📊 Model Benchmark Evaluation

| Model | MAE (Lakhs ₹) | RMSE (Lakhs ₹) | $R^2$ Score | Performance Rank |
| :--- | :---: | :---: | :---: | :---: |
| **Gradient Boosting Regressor** | **0.5111** | **0.6740** | **0.9682** | 🥇 Best Model |
| **Random Forest Regressor** | 0.5554 | 0.7422 | 0.9615 | 🥈 Runner Up |
| **Ridge Regression** | 1.1857 | 1.6940 | 0.7992 | 🥉 3rd |
| **Linear Regression** | 1.1894 | 1.6988 | 0.7981 | 4th |

---

### 📈 Visualizations & Key Findings

#### 1. Distribution of Selling Prices
![Price Distribution](visualizations/01_selling_price_distribution.png)
- Right-skewed distribution typical of vehicle markets, with mass market hatchbacks and sedans clustered between ₹2–7 Lakhs and premium SUVs reaching above ₹25 Lakhs.

#### 2. Selling Price vs. Fuel Type
![Price vs Fuel](visualizations/02_price_vs_fuel_type.png)
- Diesel vehicles retain superior absolute valuation in the used car market due to commercial utility and higher initial acquisition costs.

#### 3. Depreciation Trajectory (Price vs. Age)
![Price vs Age](visualizations/03_price_vs_car_age.png)
- Consistent downward curve with vehicles losing ~40-50% of value within the first 6–7 years. Automatic transmissions preserve higher resale margins.

#### 4. Correlation Heatmap
![Correlation Heatmap](visualizations/04_correlation_heatmap.png)
- **Present Price** is the dominant positive predictor ($r \approx 0.88$).
- **Car Age** is the primary negative predictor ($r \approx -0.58$).

#### 5. Actual vs. Predicted Prices
![Actual vs Predicted](visualizations/05_actual_vs_predicted_prices.png)
- Points cluster tightly along the $y = x$ identity line, proving high predictive fidelity of the Gradient Boosting Regressor.

#### 6. Residual Error Distribution
![Residuals](visualizations/06_residuals_distribution.png)
- Errors form a bell-curve centered at 0, confirming the model does not suffer from systematic under- or over-estimation bias.

#### 7. Top Feature Importances
![Feature Importance](visualizations/07_top_feature_importances.png)
- `Present_Price` accounts for >70% of feature weight, followed by `Car_Age` and `Kms_Driven`.

---

### 🚀 How to Run

1. Clone repository:
```bash
git clone https://github.com/Gallachandana1/OIBSIP.git
cd OIBSIP/DataScience-Task3-CarPricePrediction
```

2. Run Python script:
```bash
python car_price_prediction.py
```

3. Open Jupyter Notebook:
```bash
jupyter notebook Car_Price_Prediction.ipynb
```

---

### 📹 Video Walkthrough & Title Card Instructions
As required by Oasis Infobyte guidelines:
- **First 2 seconds static title card:**
  ```text
  Full Name: Galla Chandana
  Assigned Track: Data Science
  Task Title: Car Price Prediction with Machine Learning (Task 3)
  ```
- **Walkthrough:** Demonstrate the data preprocessing pipeline, explain feature engineering, run the model comparison table, and showcase actual vs. predicted price plots.

### 💼 LinkedIn Submission Template
```text
I am pleased to announce the completion of Task 3: "Car Price Prediction with Machine Learning" during my Data Science Internship with Oasis Infobyte! 🚗💻

In this project, I processed used car market data, engineered features (Car Age & Brand segmentation), and trained multiple regression algorithms (Linear, Ridge, Random Forest, and Gradient Boosting). The Gradient Boosting Regressor achieved an outstanding R² score of 0.9682 with a Mean Absolute Error of just ₹0.51 Lakhs.

GitHub Repository: https://github.com/Gallachandana1/OIBSIP

Heartfelt thanks to Oasis Infobyte for this rewarding opportunity!

#oasisinfobyte #datascience #machinelearning #python #carpriceprediction #gradientboosting #scikitlearn #internship
```

