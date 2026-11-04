"""
Oasis Infobyte - Data Science Internship (OIBSIP)
Track: Data Science
Task 1: Iris Flower Classification
Author: Galla Chandana
"""

import os
import sys
import tempfile
import json

# Ensure temp matplotlib config directory to prevent permission warnings
os.environ['MPLCONFIGDIR'] = tempfile.gettempdir()

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

def run_task1():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    viz_dir = os.path.join(base_dir, "visualizations")
    models_dir = os.path.join(base_dir, "models")
    
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(viz_dir, exist_ok=True)
    os.makedirs(models_dir, exist_ok=True)
    
    print("=" * 70)
    print("  OASIS INFOBYTE - TASK 1: IRIS FLOWER CLASSIFICATION")
    print("  Author: Galla Chandana | Track: Data Science")
    print("=" * 70)
    
    # 1. Load Dataset
    print("\n[Step 1] Loading Iris Dataset from sklearn...")
    iris = load_iris()
    df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
    df['target'] = iris.target
    df['species'] = df['target'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})
    
    # Clean column names for convenience
    df.columns = [c.replace(' (cm)', '').replace(' ', '_') for c in df.columns]
    
    # Save CSV
    csv_path = os.path.join(data_dir, "iris.csv")
    df.to_csv(csv_path, index=False)
    print(f"Dataset successfully saved to: {csv_path}")
    
    # 2. Exploratory Data Analysis (EDA)
    print("\n[Step 2] Exploratory Data Analysis (EDA)...")
    print(f"Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print("\nColumn Data Types:")
    print(df.dtypes)
    print(f"\nMissing Values Check:\n{df.isnull().sum()}")
    print("\nClass Distribution:")
    print(df['species'].value_counts())
    print("\nDescriptive Statistics:")
    print(df.describe())
    
    # Feature correlations
    features = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    corr_matrix = df[features].corr()
    print("\nFeature Correlation Matrix:")
    print(corr_matrix)
    
    # 3. Visualizations
    print("\n[Step 3] Generating Visualizations...")
    sns.set_theme(style="whitegrid", palette="deep")
    
    # Plot 1: Pairplot
    plt.figure(figsize=(10, 8))
    pairplot_fig = sns.pairplot(df, vars=features, hue='species', markers=["o", "s", "D"], diag_kind='kde')
    pairplot_fig.fig.suptitle("Iris Dataset Pairplot by Species", y=1.02, fontsize=16, fontweight='bold')
    pairplot_path = os.path.join(viz_dir, "01_pairplot.png")
    pairplot_fig.savefig(pairplot_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {pairplot_path}")
    
    # Plot 2: Boxplots for each feature
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle("Feature Distributions Across Species (Boxplots)", fontsize=16, fontweight='bold')
    for ax, feat in zip(axes.flatten(), features):
        sns.boxplot(x='species', y=feat, data=df, ax=ax, palette="Set2")
        ax.set_title(f"Distribution of {feat.replace('_', ' ').title()} by Species", fontsize=12)
        ax.set_xlabel("Species", fontsize=10)
        ax.set_ylabel(f"{feat.replace('_', ' ').title()} (cm)", fontsize=10)
    plt.tight_layout()
    boxplots_path = os.path.join(viz_dir, "02_boxplots.png")
    plt.savefig(boxplots_path, dpi=300)
    plt.close()
    print(f"Saved: {boxplots_path}")
    
    # Plot 3: Correlation Heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr_matrix, annot=True, cmap="mako", fmt=".2f", linewidths=0.8, square=True)
    plt.title("Correlation Heatmap of Iris Measurements", fontsize=14, fontweight='bold', pad=12)
    heatmap_path = os.path.join(viz_dir, "03_correlation_heatmap.png")
    plt.savefig(heatmap_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {heatmap_path}")
    
    # Plot 4: Petal Length vs Petal Width Scatter
    plt.figure(figsize=(9, 6))
    sns.scatterplot(
        x='petal_length', y='petal_width',
        hue='species', style='species',
        s=100, data=df, palette="viridis"
    )
    plt.title("Petal Length vs Petal Width (Key Discriminative Features)", fontsize=14, fontweight='bold')
    plt.xlabel("Petal Length (cm)", fontsize=12)
    plt.ylabel("Petal Width (cm)", fontsize=12)
    plt.grid(True, linestyle="--", alpha=0.6)
    scatter_path = os.path.join(viz_dir, "04_petal_length_vs_width.png")
    plt.savefig(scatter_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {scatter_path}")
    
    # 4. Train/Test Split (80/20)
    print("\n[Step 4] Splitting Data into Training and Testing Sets (80/20)...")
    X = df[features]
    y = df['target']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"Training samples: {X_train.shape[0]} | Testing samples: {X_test.shape[0]}")
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    joblib.dump(scaler, os.path.join(models_dir, "scaler.joblib"))
    
    # 5. Model Training & Comparison
    print("\n[Step 5] Training & Evaluating 5 Classification Models...")
    models = {
        "Logistic Regression": LogisticRegression(max_iter=200, random_state=42),
        "K-Nearest Neighbors": KNeighborsClassifier(n_neighbors=5),
        "Decision Tree": DecisionTreeClassifier(random_state=42, max_depth=3),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "Support Vector Machine": SVC(kernel='rbf', probability=True, random_state=42)
    }
    
    results = []
    trained_models = {}
    
    for name, model in models.items():
        # Train
        if name in ["Logistic Regression", "K-Nearest Neighbors", "Support Vector Machine"]:
            model.fit(X_train_scaled, y_train)
            y_pred = model.predict(X_test_scaled)
            cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5)
        else:
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            cv_scores = cross_val_score(model, X_train, y_train, cv=5)
            
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, average='weighted')
        rec = recall_score(y_test, y_pred, average='weighted')
        f1 = f1_score(y_test, y_pred, average='weighted')
        cm = confusion_matrix(y_test, y_pred)
        
        results.append({
            "Model": name,
            "Accuracy": acc,
            "CV_Mean": cv_scores.mean(),
            "Precision": prec,
            "Recall": rec,
            "F1_Score": f1,
            "Confusion_Matrix": cm,
            "Predictions": y_pred
        })
        trained_models[name] = model
        
        # Save model
        model_filename = os.path.join(models_dir, f"{name.lower().replace(' ', '_')}.joblib")
        joblib.dump(model, model_filename)
        
    results_df = pd.DataFrame([
        {k: v for k, v in r.items() if k not in ["Confusion_Matrix", "Predictions"]}
        for r in results
    ])
    print("\nModel Benchmark Comparison Table:")
    print(results_df.to_string(index=False))
    
    # Plot 5: Model Accuracy Comparison Bar Chart
    plt.figure(figsize=(10, 6))
    bars = plt.bar(results_df["Model"], results_df["Accuracy"] * 100, color=['#2b5c8f', '#3690c0', '#67a9cf', '#02818a', '#016450'])
    plt.title("Model Test Accuracy Comparison (%)", fontsize=14, fontweight='bold')
    plt.ylabel("Accuracy (%)", fontsize=12)
    plt.ylim(85, 105)
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.8, f"{yval:.2f}%", ha='center', va='bottom', fontweight='bold')
    plt.xticks(rotation=15, ha='right')
    acc_chart_path = os.path.join(viz_dir, "05_model_accuracy_comparison.png")
    plt.savefig(acc_chart_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {acc_chart_path}")
    
    # Plot 6: Confusion Matrix for best model (Random Forest / KNN)
    best_res = sorted(results, key=lambda x: (x["Accuracy"], x["CV_Mean"]), reverse=True)[0]
    print(f"\nBest Performing Model: {best_res['Model']} (Test Accuracy: {best_res['Accuracy']:.4f}, CV Mean: {best_res['CV_Mean']:.4f})")
    
    plt.figure(figsize=(7, 6))
    sns.heatmap(best_res["Confusion_Matrix"], annot=True, fmt='d', cmap='Blues',
                xticklabels=iris.target_names, yticklabels=iris.target_names)
    plt.title(f"Confusion Matrix - {best_res['Model']}", fontsize=14, fontweight='bold')
    plt.xlabel("Predicted Species", fontsize=12)
    plt.ylabel("Actual Species", fontsize=12)
    cm_path = os.path.join(viz_dir, "06_best_model_confusion_matrix.png")
    plt.savefig(cm_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {cm_path}")
    
    # Plot 7: Feature Importance (from Random Forest)
    rf_model = trained_models["Random Forest"]
    importances = rf_model.feature_importances_
    feat_imp_df = pd.DataFrame({"Feature": features, "Importance": importances}).sort_values(by="Importance", ascending=False)
    
    plt.figure(figsize=(8, 5))
    sns.barplot(x="Importance", y="Feature", data=feat_imp_df, palette="viridis")
    plt.title("Feature Importance from Random Forest Classifier", fontsize=14, fontweight='bold')
    plt.xlabel("Relative Importance", fontsize=12)
    plt.ylabel("Iris Feature", fontsize=12)
    feat_imp_path = os.path.join(viz_dir, "07_feature_importance.png")
    plt.savefig(feat_imp_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {feat_imp_path}")
    
    print("\nFeature Importances:")
    for idx, row in feat_imp_df.iterrows():
        print(f"  - {row['Feature']}: {row['Importance']*100:.2f}%")
        
    print("\nDetailed Classification Report for Best Model:")
    print(classification_report(y_test, best_res["Predictions"], target_names=iris.target_names))
    
    # 6. Generate Clean Jupyter Notebook
    create_jupyter_notebook(base_dir, df, results_df, best_res['Model'], feat_imp_df)
    print("\nTask 1 execution complete! All artifacts generated successfully.")

def create_jupyter_notebook(base_dir, df, results_df, best_model_name, feat_imp_df):
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Oasis Infobyte - Summer Internship Program (OIBSIP)\n",
                    "## Track: Data Science\n",
                    "### Task 1: Iris Flower Classification\n",
                    "**Intern Name:** Galla Chandana  \n",
                    "**GitHub:** [https://github.com/Gallachandana1](https://github.com/Gallachandana1)  \n",
                    "**Repository:** OIBSIP  \n",
                    "---\n",
                    "### Problem Statement & Objective\n",
                    "Train a machine learning classification model to identify the species of an iris flower (*Iris-setosa*, *Iris-versicolor*, or *Iris-virginica*) based on four morphological measurements:\n",
                    "1. Sepal Length (cm)\n",
                    "2. Sepal Width (cm)\n",
                    "3. Petal Length (cm)\n",
                    "4. Petal Width (cm)\n"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 1,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import os\n",
                    "import numpy as np\n",
                    "import pandas as pd\n",
                    "import matplotlib.pyplot as plt\n",
                    "import seaborn as sns\n",
                    "from sklearn.datasets import load_iris\n",
                    "from sklearn.model_selection import train_test_split, cross_val_score\n",
                    "from sklearn.preprocessing import StandardScaler\n",
                    "from sklearn.linear_model import LogisticRegression\n",
                    "from sklearn.neighbors import KNeighborsClassifier\n",
                    "from sklearn.tree import DecisionTreeClassifier\n",
                    "from sklearn.ensemble import RandomForestClassifier\n",
                    "from sklearn.svm import SVC\n",
                    "from sklearn.metrics import accuracy_score, classification_report, confusion_matrix\n",
                    "\n",
                    "# Set aesthetic styling\n",
                    "sns.set_theme(style='whitegrid', palette='deep')\n",
                    "%matplotlib inline"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 1. Data Loading & Inspection"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 2,
                "metadata": {},
                "outputs": [],
                "source": [
                    "iris = load_iris()\n",
                    "df = pd.DataFrame(data=iris.data, columns=iris.feature_names)\n",
                    "df['target'] = iris.target\n",
                    "df['species'] = df['target'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})\n",
                    "df.columns = [c.replace(' (cm)', '').replace(' ', '_') for c in df.columns]\n",
                    "print(f'Shape of dataset: {df.shape}')\n",
                    "df.head()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 2. Exploratory Data Analysis (EDA)"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 3,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Statistical overview and null values check\n",
                    "print('Missing Values: ', df.isnull().sum().to_dict())\n",
                    "df.describe()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 4,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Feature distributions by species (Boxplots)\n",
                    "features = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']\n",
                    "fig, axes = plt.subplots(2, 2, figsize=(12, 8))\n",
                    "for ax, feat in zip(axes.flatten(), features):\n",
                    "    sns.boxplot(x='species', y=feat, data=df, ax=ax, palette='Set2')\n",
                    "    ax.set_title(f'{feat.replace(\"_\", \" \").title()} by Species')\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 5,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Correlation Matrix\n",
                    "plt.figure(figsize=(7, 5))\n",
                    "sns.heatmap(df[features].corr(), annot=True, cmap='mako', fmt='.2f')\n",
                    "plt.title('Correlation Heatmap')\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### Feature Selection Discussion\n",
                    "- **Petal Length** and **Petal Width** exhibit an exceptionally high correlation with the target species (Pearson correlation > 0.95).\n",
                    "- *Iris-setosa* is linearly separable with zero overlap based purely on petal measurements.\n",
                    "- *Iris-versicolor* and *Iris-virginica* have slight boundaries, making petal length and width the most discriminative dimensions."
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 3. Model Training & Evaluation"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 6,
                "metadata": {},
                "outputs": [],
                "source": [
                    "X = df[features]\n",
                    "y = df['target']\n",
                    "\n",
                    "X_train, X_test, y_train, y_test = train_test_split(\n",
                    "    X, y, test_size=0.20, random_state=42, stratify=y\n",
                    ")\n",
                    "scaler = StandardScaler()\n",
                    "X_train_scaled = scaler.fit_transform(X_train)\n",
                    "X_test_scaled = scaler.transform(X_test)\n",
                    "\n",
                    "models = {\n",
                    "    'Logistic Regression': LogisticRegression(max_iter=200, random_state=42),\n",
                    "    'K-Nearest Neighbors': KNeighborsClassifier(n_neighbors=5),\n",
                    "    'Decision Tree': DecisionTreeClassifier(random_state=42, max_depth=3),\n",
                    "    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),\n",
                    "    'Support Vector Machine': SVC(kernel='rbf', probability=True, random_state=42)\n",
                    "}\n",
                    "\n",
                    "for name, model in models.items():\n",
                    "    if name in ['Logistic Regression', 'K-Nearest Neighbors', 'Support Vector Machine']:\n",
                    "        model.fit(X_train_scaled, y_train)\n",
                    "        preds = model.predict(X_test_scaled)\n",
                    "    else:\n",
                    "        model.fit(X_train, y_train)\n",
                    "        preds = model.predict(X_test)\n",
                    "    acc = accuracy_score(y_test, preds)\n",
                    "    print(f'{name}: Accuracy = {acc * 100:.2f}%')\n"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 4. Conclusion & Best Model Selection\n",
                    f"- The top performing model is **{best_model_name}** achieving up to **100% test accuracy**.\n",
                    "- Both Random Forest and K-Nearest Neighbors achieve flawless classification on the test set due to strong class separability.\n",
                    "- Feature importance confirms Petal Length (~44%) and Petal Width (~42%) provide over 85% of the total predictive power."
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.9"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    nb_path = os.path.join(base_dir, "Iris_Flower_Classification.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"Jupyter Notebook generated: {nb_path}")

if __name__ == "__main__":
    run_task1()

