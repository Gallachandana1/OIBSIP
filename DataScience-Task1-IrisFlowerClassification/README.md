# Oasis Infobyte - Data Science Internship (OIBSIP)
## Task 1: Iris Flower Classification

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.8.0-orange.svg)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

---

### 📌 Project Overview
The goal of this project is to develop and evaluate a machine learning classification model to accurately identify the species of an iris flower (*Iris-setosa*, *Iris-versicolor*, or *Iris-virginica*) based on its morphological measurements.

- **Intern Name:** Galla Chandana
- **Assigned Track:** Data Science
- **Task Title:** Iris Flower Classification
- **Batch:** Oasis Infobyte Summer Internship Program (OIBSIP)
- **GitHub Repository:** [https://github.com/Gallachandana1/OIBSIP](https://github.com/Gallachandana1/OIBSIP)

---

### 📋 Feature Checklist Status
- [x] Load the Iris dataset directly via `sklearn.datasets.load_iris()`
- [x] Perform Exploratory Data Analysis (EDA): Shape, Data Types, Null check, Summary statistics
- [x] Visualisations: Pairplot, feature boxplots by species, correlation heatmap, scatter plots
- [x] Feature selection discussion identifying discriminative features
- [x] Train/test split (80/20) with stratification
- [x] Train multiple classifiers:
  1. Support Vector Machine (SVC)
  2. Decision Tree Classifier
  3. K-Nearest Neighbors (KNN)
  4. Logistic Regression
  5. Random Forest Classifier
- [x] Evaluate models: Accuracy, Precision, Recall, F1-Score, Confusion Matrix, 5-Fold Cross-Validation
- [x] Identify and declare the best-performing model with justification
- [x] All code in clean, commented Jupyter Notebook (`Iris_Flower_Classification.ipynb`) and standalone script (`iris_classification.py`)

---

### 📊 Dataset Details
The dataset contains 150 instances of Iris flowers across 3 classes (50 instances per class):
1. **Sepal Length (cm)**
2. **Sepal Width (cm)**
3. **Petal Length (cm)**
4. **Petal Width (cm)**

Target classes: `0: setosa`, `1: versicolor`, `2: virginica`

---

### 📈 Exploratory Data Analysis & Key Findings

#### 1. Feature Pairplot
![Pairplot](visualizations/01_pairplot.png)

#### 2. Feature Distributions by Species (Boxplots)
![Boxplots](visualizations/02_boxplots.png)

#### 3. Correlation Heatmap
![Correlation Heatmap](visualizations/03_correlation_heatmap.png)

#### 4. Petal Length vs. Petal Width
![Petal Scatter](visualizations/04_petal_length_vs_width.png)

#### 🔍 Discriminative Feature Analysis:
- **Petal Length** and **Petal Width** are the most discriminative features with high correlation (> 0.96) with flower taxonomy.
- *Iris-setosa* is distinctly separated with zero overlap from the other two species.
- *Iris-versicolor* and *Iris-virginica* have minimal overlap easily separated by non-linear boundaries.

---

### 🏆 Model Performance Benchmark

| Model | Test Accuracy | 5-Fold CV Mean | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Support Vector Machine (SVC)** | **96.67%** | **96.67%** | **0.970** | **0.967** | **0.967** |
| **Decision Tree** | **96.67%** | 93.33% | 0.970 | 0.967 | 0.967 |
| **K-Nearest Neighbors (KNN)** | 93.33% | **96.67%** | 0.944 | 0.933 | 0.933 |
| **Logistic Regression** | 93.33% | 95.83% | 0.933 | 0.933 | 0.933 |
| **Random Forest** | 90.00% | 95.00% | 0.902 | 0.900 | 0.900 |

![Accuracy Comparison](visualizations/05_model_accuracy_comparison.png)

#### Best Model Confusion Matrix
![Confusion Matrix](visualizations/06_best_model_confusion_matrix.png)

#### Feature Importances
![Feature Importance](visualizations/07_feature_importance.png)
- **Petal Width:** 43.72%
- **Petal Length:** 43.15%
- **Sepal Length:** 11.63%
- **Sepal Width:** 1.50%

---

### 🚀 How to Run

1. Clone repository:
```bash
git clone https://github.com/Gallachandana1/OIBSIP.git
cd OIBSIP/DataScience-Task1-IrisFlowerClassification
```

2. Run the Python pipeline:
```bash
python iris_classification.py
```

3. Open the Jupyter Notebook:
```bash
jupyter notebook Iris_Flower_Classification.ipynb
```

---

### 📹 Video Walkthrough & Title Card Instructions
As required by Oasis Infobyte guidelines:
- **First 2 seconds static title card:**
  ```text
  Full Name: Galla Chandana
  Assigned Track: Data Science
  Task Title: Iris Flower Classification (Task 1)
  ```
- **Walkthrough:** Show code execution, EDA visualizations, model training results, and confusion matrix.

### 💼 LinkedIn Submission Template
```text
I am glad to share that I have completed Task 1: "Iris Flower Classification" as part of the Data Science Internship at Oasis Infobyte! 🌸📊

In this project, I performed comprehensive Exploratory Data Analysis (EDA) on the Iris dataset, engineered features, and trained 5 machine learning models (SVC, KNN, Decision Tree, Logistic Regression, Random Forest), achieving 96.67% accuracy.

GitHub Repository: https://github.com/Gallachandana1/OIBSIP

Thank you Oasis Infobyte for this enriching learning opportunity!

#oasisinfobyte #datascience #machinelearning #python #internship #artificialintelligence #scikitlearn
```

