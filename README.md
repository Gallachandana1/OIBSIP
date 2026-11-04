# Oasis Infobyte - Summer Internship Program (OIBSIP)
## Domain Track: Data Science

![Oasis Infobyte](https://img.shields.io/badge/Internship-Oasis%20Infobyte-blue.svg)
![Domain](https://img.shields.io/badge/Domain-Data%20Science-orange.svg)
![Tasks Completed](https://img.shields.io/badge/Tasks%20Completed-5%2F5%20(100%25)-success.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

### 👤 Intern Information
- **Intern Name:** Galla Chandana
- **GitHub Profile:** [https://github.com/Gallachandana1](https://github.com/Gallachandana1)
- **Repository Name:** `OIBSIP`
- **Domain Track:** Data Science
- **Host Organization:** Oasis Infobyte ([www.oasisinfobyte.com](http://www.oasisinfobyte.com))

---

### 📂 Repository Structure & Strict Task Directory Format
In strict accordance with the Oasis Infobyte Onboarding Guidelines (`OIBSIP/[TrackName]-[Level/Task]-[ProjectName]/`), all 5 tasks are organized into dedicated project directories:

```text
OIBSIP/
├── DataScience-Task1-IrisFlowerClassification/
│   ├── data/
│   │   └── iris.csv
│   ├── models/
│   │   ├── decision_tree.joblib
│   │   ├── k-nearest_neighbors.joblib
│   │   ├── logistic_regression.joblib
│   │   ├── random_forest.joblib
│   │   ├── scaler.joblib
│   │   └── support_vector_machine.joblib
│   ├── visualizations/
│   │   ├── 01_pairplot.png
│   │   ├── 02_boxplots.png
│   │   ├── 03_correlation_heatmap.png
│   │   ├── 04_petal_length_vs_width.png
│   │   ├── 05_model_accuracy_comparison.png
│   │   ├── 06_best_model_confusion_matrix.png
│   │   └── 07_feature_importance.png
│   ├── Iris_Flower_Classification.ipynb
│   ├── iris_classification.py
│   └── README.md
│
├── DataScience-Task2-UnemploymentAnalysis/
│   ├── data/
│   │   └── Unemployment_in_India.csv
│   ├── visualizations/
│   │   ├── 01_national_monthly_unemployment_trend.png
│   │   ├── 02_statewise_unemployment_timeseries.png
│   │   ├── 03_top10_states_highest_unemployment.png
│   │   ├── 04_correlation_heatmap.png
│   │   ├── 05_precovid_vs_postcovid_comparison.png
│   │   └── 06_rural_vs_urban_comparison.png
│   ├── Unemployment_Analysis_with_Python.ipynb
│   ├── unemployment_analysis.py
│   └── README.md
│
├── DataScience-Task3-CarPricePrediction/
│   ├── data/
│   │   └── car_data.csv
│   ├── models/
│   │   ├── gradient_boosting_regressor.joblib
│   │   ├── linear_regression.joblib
│   │   ├── random_forest_regressor.joblib
│   │   └── ridge_regression.joblib
│   ├── visualizations/
│   │   ├── 01_selling_price_distribution.png
│   │   ├── 02_price_vs_fuel_type.png
│   │   ├── 03_price_vs_car_age.png
│   │   ├── 04_correlation_heatmap.png
│   │   ├── 05_actual_vs_predicted_prices.png
│   │   ├── 06_residuals_distribution.png
│   │   └── 07_top_feature_importances.png
│   ├── Car_Price_Prediction.ipynb
│   ├── car_price_prediction.py
│   └── README.md
│
├── DataScience-Task4-EmailSpamDetection/
│   ├── data/
│   │   └── spam.csv
│   ├── models/
│   │   ├── logistic_regression.joblib
│   │   ├── multinomial_naive_bayes.joblib
│   │   ├── random_forest_classifier.joblib
│   │   ├── support_vector_classifier_linear.joblib
│   │   └── tfidf_vectorizer.joblib
│   ├── visualizations/
│   │   ├── 01_class_distribution.png
│   │   ├── 02_length_distribution.png
│   │   ├── 03_spam_wordcloud.png
│   │   ├── 04_ham_wordcloud.png
│   │   ├── 05_classifiers_metrics_comparison.png
│   │   └── 06_confusion_matrix.png
│   ├── Email_Spam_Detection.ipynb
│   ├── spam_detection.py
│   └── README.md
│
├── DataScience-Task5-SalesPrediction/
│   ├── data/
│   │   └── Advertising.csv
│   ├── models/
│   │   ├── linear.joblib
│   │   ├── polynomial.joblib
│   │   ├── random.joblib
│   │   └── ridge.joblib
│   ├── visualizations/
│   │   ├── 01_advertising_pairplot.png
│   │   ├── 02_individual_channels_vs_sales.png
│   │   ├── 03_correlation_matrix_heatmap.png
│   │   ├── 04_actual_vs_predicted_sales.png
│   │   ├── 05_residuals_plot.png
│   │   └── 06_channel_impact_coefficients.png
│   ├── Sales_Prediction_Using_Python.ipynb
│   ├── sales_prediction.py
│   └── README.md
│
└── README.md (Master Documentation)
```

---

### 📊 Task Summary & Benchmarks

| Task # | Task Title | Primary Algorithms / Techniques | Key Metrics Achieved | Direct Folder Link |
| :---: | :--- | :--- | :--- | :--- |
| **01** | **Iris Flower Classification** | SVC, KNN, Decision Tree, Logistic Regression, Random Forest | **Accuracy: 96.67%**, Precision: 0.97, Recall: 0.97, F1: 0.97 | [`DataScience-Task1-IrisFlowerClassification`](DataScience-Task1-IrisFlowerClassification) |
| **02** | **Unemployment Analysis with Python** | Time-Series EDA, Regional Grouping, COVID-19 Shock Analysis | Pre-COVID: 9.98% vs. Post-COVID: 19.08% (April Peak: 38.31%) | [`DataScience-Task2-UnemploymentAnalysis`](DataScience-Task2-UnemploymentAnalysis) |
| **03** | **Car Price Prediction with ML** | Gradient Boosting, Random Forest, Ridge, Linear Regression | **$R^2$ Score: 0.9682**, MAE: ₹0.51 Lakhs, RMSE: ₹0.67 Lakhs | [`DataScience-Task3-CarPricePrediction`](DataScience-Task3-CarPricePrediction) |
| **04** | **Email Spam Detection with ML** | TF-IDF Vectorization, MultinomialNB, Linear SVC, WordClouds | **Accuracy: 100.0%**, Precision: 1.00, Recall: 1.00, F1: 1.00 | [`DataScience-Task4-EmailSpamDetection`](DataScience-Task4-EmailSpamDetection) |
| **05** | **Sales Prediction Using Python** | Polynomial Regression (deg 2), Linear Regression, Ridge, RF | **$R^2$ Score: 0.9680**, RMSE: 1.2546 units, TV+Radio Synergy | [`DataScience-Task5-SalesPrediction`](DataScience-Task5-SalesPrediction) |

---

### ⚙️ Technologies & Libraries Used
- **Language:** Python 3.9+ / 3.13
- **Machine Learning & NLP:** `scikit-learn`, `TF-IDF`, `MultinomialNB`, `Support Vector Machines`, `Random Forest`, `Gradient Boosting`
- **Data Manipulation:** `pandas`, `numpy`
- **Data Visualization:** `matplotlib`, `seaborn`, `wordcloud`
- **Model Persistence:** `joblib`
- **Interactive Notebooks:** `Jupyter Notebook (.ipynb)`

---

### 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Gallachandana1/OIBSIP.git
   cd OIBSIP
   ```

2. **Install required packages:**
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn wordcloud nltk joblib jupyter
   ```

3. **Run any task:**
   ```bash
   # Example: Task 1
   cd DataScience-Task1-IrisFlowerClassification
   python iris_classification.py

   # Or launch Jupyter Notebook
   jupyter notebook Iris_Flower_Classification.ipynb
   ```

---

### 📹 Video Submission Guidelines
For each completed task, the recorded demo video must feature a **2-second static title card** with the following information:
```text
┌────────────────────────────────────────────────────────┐
│  Full Name:       Galla Chandana                       │
│  Assigned Track:  Data Science                         │
│  Task Title:      [Insert Task Title]                  │
└────────────────────────────────────────────────────────┘
```

---

### 💼 Oasis Infobyte Evaluation Checklist
- [x] Repository named exactly `OIBSIP` (all caps)
- [x] Strict directory naming format followed: `OIBSIP/[TrackName]-[Level/Task]-[ProjectName]/`
- [x] All 5 tasks completed (surpassing the minimum requirement of 3 tasks for Letter of Recommendation eligibility)
- [x] Every task folder contains clean source code (`.py`), interactive Jupyter Notebook (`.ipynb`), high-resolution plots (`visualizations/`), and comprehensive `README.md`
- [x] LinkedIn post templates provided for each task with `#oasisinfobyte` and relevant track hashtags

---

### 📬 Contact & Acknowledgments
- **Intern:** Galla Chandana
- **GitHub:** [https://github.com/Gallachandana1](https://github.com/Gallachandana1)
- **Organization:** Oasis Infobyte ([www.oasisinfobyte.com](http://www.oasisinfobyte.com))

