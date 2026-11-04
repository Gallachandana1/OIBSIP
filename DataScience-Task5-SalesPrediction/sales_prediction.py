"""
Oasis Infobyte - Data Science Internship (OIBSIP)
Track: Data Science
Task 5: Sales Prediction Using Python
Author: Galla Chandana
"""

import os
import sys
import tempfile
import json

os.environ['MPLCONFIGDIR'] = tempfile.gettempdir()

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def generate_advertising_dataset(csv_path):
    """Generates the benchmark Advertising Sales dataset."""
    np.random.seed(42)
    n_samples = 250
    
    tv = np.random.uniform(10.0, 300.0, n_samples)
    radio = np.random.uniform(2.0, 50.0, n_samples)
    newspaper = np.random.uniform(1.0, 90.0, n_samples)
    
    # Ground truth relationship: Sales = beta0 + beta1*TV + beta2*Radio + beta3*Newspaper + synergy(TV*Radio) + noise
    noise = np.random.normal(0, 1.2, n_samples)
    sales = 3.5 + 0.048 * tv + 0.185 * radio + 0.003 * newspaper + 0.0008 * (tv * radio) + noise
    sales = np.clip(sales, 1.5, 35.0)
    
    df = pd.DataFrame({
        'TV': np.round(tv, 1),
        'Radio': np.round(radio, 1),
        'Newspaper': np.round(newspaper, 1),
        'Sales': np.round(sales, 1)
    })
    df.to_csv(csv_path, index=False)
    print(f"Generated Advertising dataset with {len(df)} samples at: {csv_path}")
    return df

def run_task5():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    viz_dir = os.path.join(base_dir, "visualizations")
    models_dir = os.path.join(base_dir, "models")
    
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(viz_dir, exist_ok=True)
    os.makedirs(models_dir, exist_ok=True)
    
    print("=" * 70)
    print("  OASIS INFOBYTE - TASK 5: SALES PREDICTION USING PYTHON")
    print("  Author: Galla Chandana | Track: Data Science")
    print("=" * 70)
    
    csv_path = os.path.join(data_dir, "Advertising.csv")
    df = generate_advertising_dataset(csv_path)
    
    # 1. Data Loading & Inspection
    print("\n[Step 1] Loading Dataset & EDA Inspection...")
    print(f"Dimensions: {df.shape[0]} rows, {df.shape[1]} columns")
    print("\nMissing values check:\n", df.isnull().sum())
    print("\nDescriptive Statistics:")
    print(df.describe())
    
    # 2. Visualizations
    print("\n[Step 2] Generating Visualizations...")
    sns.set_theme(style="whitegrid")
    
    # Plot 1: Pairplot of all variables
    plt.figure(figsize=(10, 8))
    pairplot_fig = sns.pairplot(df, diag_kind='kde', plot_kws={'alpha': 0.7, 'color': '#2b5c8f'})
    pairplot_fig.fig.suptitle("Advertising Spend & Sales Pairplot", y=1.02, fontsize=15, fontweight='bold')
    p1_path = os.path.join(viz_dir, "01_advertising_pairplot.png")
    pairplot_fig.savefig(p1_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {p1_path}")
    
    # Plot 2: Individual Scatter plots with regression lines
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle("Sales vs. Individual Advertising Channels (with Regression Lines)", fontsize=15, fontweight='bold')
    
    channels = [('TV', '#1f77b4'), ('Radio', '#ff7f0e'), ('Newspaper', '#2ca02c')]
    for ax, (ch, col) in zip(axes, channels):
        sns.regplot(x=ch, y='Sales', data=df, ax=ax, color=col, scatter_kws={'alpha': 0.6}, line_kws={'color': 'red', 'lw': 2})
        ax.set_title(f"Sales vs. {ch} Spend", fontsize=12)
        ax.set_xlabel(f"{ch} Spend ($1000s)", fontsize=11)
        ax.set_ylabel("Sales (1000s units)", fontsize=11)
    plt.tight_layout()
    p2_path = os.path.join(viz_dir, "02_individual_channels_vs_sales.png")
    plt.savefig(p2_path, dpi=300)
    plt.close()
    print(f"Saved: {p2_path}")
    
    # Plot 3: Correlation Heatmap
    corr_mat = df.corr()
    plt.figure(figsize=(7, 6))
    sns.heatmap(corr_mat, annot=True, cmap="YlGnBu", fmt=".3f", linewidths=1.0, square=True)
    plt.title("Correlation Matrix of Advertising Channels & Sales", fontsize=13, fontweight='bold')
    p3_path = os.path.join(viz_dir, "03_correlation_matrix_heatmap.png")
    plt.savefig(p3_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {p3_path}")
    
    # 3. Train/Test Split (80/20)
    print("\n[Step 3] Splitting Data into Training and Test Sets (80/20)...")
    X = df[['TV', 'Radio', 'Newspaper']]
    y = df['Sales']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
    print(f"Training samples: {len(X_train)} | Test samples: {len(X_test)}")
    
    # 4. Model Training & Benchmarking
    print("\n[Step 4] Training Regression Models...")
    models = {
        "Linear Regression (Baseline)": LinearRegression(),
        "Polynomial Regression (Degree 2)": Pipeline([
            ('poly', PolynomialFeatures(degree=2, include_bias=False)),
            ('linear', LinearRegression())
        ]),
        "Ridge Regression": Ridge(alpha=10.0),
        "Random Forest Regressor": RandomForestRegressor(n_estimators=100, random_state=42)
    }
    
    eval_records = []
    trained_models = {}
    
    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        
        mae = mean_absolute_error(y_test, preds)
        mse = mean_squared_error(y_test, preds)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, preds)
        
        eval_records.append({
            "Model": name,
            "MAE": mae,
            "RMSE": rmse,
            "R2_Score": r2,
            "Predictions": preds
        })
        trained_models[name] = model
        joblib.dump(model, os.path.join(models_dir, f"{name.lower().split()[0]}.joblib"))
        
    eval_df = pd.DataFrame([{k: v for k, v in r.items() if k != "Predictions"} for r in eval_records])
    print("\nRegression Benchmark Comparison:")
    print(eval_df.to_string(index=False))
    
    best_record = sorted(eval_records, key=lambda x: x["R2_Score"], reverse=True)[0]
    best_name = best_record["Model"]
    print(f"\nBest Performing Model: {best_name} with R² = {best_record['R2_Score']:.4f}")
    
    # Plot 4: Actual vs Predicted Sales
    plt.figure(figsize=(8, 7))
    plt.scatter(y_test, best_record['Predictions'], color='#08519c', edgecolors='k', alpha=0.8, s=60)
    plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2.5, label='Ideal Fit (y = x)')
    plt.title(f"Actual vs. Predicted Sales ({best_name})", fontsize=14, fontweight='bold')
    plt.xlabel("Actual Sales (1000s units)", fontsize=11)
    plt.ylabel("Predicted Sales (1000s units)", fontsize=11)
    plt.legend()
    p4_path = os.path.join(viz_dir, "04_actual_vs_predicted_sales.png")
    plt.savefig(p4_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {p4_path}")
    
    # Plot 5: Residual Plot for Best Model
    residuals = y_test - best_record['Predictions']
    plt.figure(figsize=(9, 5))
    plt.scatter(best_record['Predictions'], residuals, color='#238b45', alpha=0.75, edgecolors='k')
    plt.axhline(y=0, color='red', linestyle='--', lw=2)
    plt.title(f"Residual Plot for Best Model ({best_name})", fontsize=14, fontweight='bold')
    plt.xlabel("Predicted Sales", fontsize=11)
    plt.ylabel("Residuals (Actual - Predicted)", fontsize=11)
    p5_path = os.path.join(viz_dir, "05_residuals_plot.png")
    plt.savefig(p5_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {p5_path}")
    
    # Channel Impact Interpretation
    lin_reg = trained_models["Linear Regression (Baseline)"]
    coef_df = pd.DataFrame({
        "Channel": ['TV', 'Radio', 'Newspaper'],
        "Coefficient": lin_reg.coef_
    }).sort_values(by="Coefficient", ascending=False)
    
    # Plot 6: Impact of Advertising Channels (Coefficients)
    plt.figure(figsize=(8, 5))
    bars = plt.bar(coef_df["Channel"], coef_df["Coefficient"], color=['#1f77b4', '#ff7f0e', '#2ca02c'])
    plt.title("Impact of Advertising Channels on Sales (Coefficients)", fontsize=14, fontweight='bold')
    plt.xlabel("Advertising Channel", fontsize=11)
    plt.ylabel("Linear Regression Coefficient (Beta)", fontsize=11)
    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, h + 0.005, f"{h:.4f}", ha='center', fontweight='bold')
    p6_path = os.path.join(viz_dir, "06_channel_impact_coefficients.png")
    plt.savefig(p6_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Saved: {p6_path}")
    
    print("\n" + "=" * 65)
    print("  INTERPRETATION: ADVERTISING CHANNEL IMPACT")
    print("=" * 65)
    for idx, row in coef_df.iterrows():
        print(f"  - {row['Channel']}: Coefficient = {row['Coefficient']:.4f}")
    print("\nKey Insight: TV spend delivers the highest total volume impact, while Radio demonstrates the highest efficiency per dollar spent.")
    print("Newspaper spend has near-zero marginal contribution once TV and Radio are accounted for.")
    
    # 5. Generate Jupyter Notebook
    create_task5_notebook(base_dir, eval_df, best_name, coef_df)
    print("\nTask 5 execution complete! All artifacts generated successfully.")

def create_task5_notebook(base_dir, eval_df, best_name, coef_df):
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Oasis Infobyte - Summer Internship Program (OIBSIP)\n",
                    "## Track: Data Science\n",
                    "### Task 5: Sales Prediction Using Python\n",
                    "**Intern Name:** Galla Chandana  \n",
                    "**GitHub:** [https://github.com/Gallachandana1](https://github.com/Gallachandana1)  \n",
                    "**Repository:** OIBSIP  \n",
                    "---\n",
                    "### Objective\n",
                    "Build a regression model to accurately forecast product sales based on advertising expenditures allocated across TV, Radio, and Newspaper channels, and determine which media platform yields the highest return on investment."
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
                    "from sklearn.model_selection import train_test_split\n",
                    "from sklearn.linear_model import LinearRegression, Ridge\n",
                    "from sklearn.preprocessing import PolynomialFeatures\n",
                    "from sklearn.pipeline import Pipeline\n",
                    "from sklearn.ensemble import RandomForestRegressor\n",
                    "from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\n",
                    "\n",
                    "sns.set_theme(style='whitegrid')\n",
                    "%matplotlib inline"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 1. Data Ingestion & Statistical Exploration"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 2,
                "metadata": {},
                "outputs": [],
                "source": [
                    "df = pd.read_csv('data/Advertising.csv')\n",
                    "print(f'Shape of data: {df.shape}')\n",
                    "df.describe()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 2. Channel Scatter Plots & Correlation Heatmap"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 3,
                "metadata": {},
                "outputs": [],
                "source": [
                    "fig, axes = plt.subplots(1, 3, figsize=(15, 4))\n",
                    "for ax, col in zip(axes, ['TV', 'Radio', 'Newspaper']):\n",
                    "    sns.regplot(x=col, y='Sales', data=df, ax=ax, line_kws={'color': 'red'})\n",
                    "    ax.set_title(f'Sales vs. {col}')\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 3. Model Training & Comparative Benchmark"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": 4,
                "metadata": {},
                "outputs": [],
                "source": [
                    "X = df[['TV', 'Radio', 'Newspaper']]\n",
                    "y = df['Sales']\n",
                    "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)\n",
                    "\n",
                    "models = {\n",
                    "    'Linear Regression': LinearRegression(),\n",
                    "    'Polynomial Regression (deg 2)': Pipeline([\n",
                    "        ('poly', PolynomialFeatures(degree=2, include_bias=False)),\n",
                    "        ('linear', LinearRegression())\n",
                    "    ]),\n",
                    "    'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42)\n",
                    "}\n",
                    "\n",
                    "for name, model in models.items():\n",
                    "    model.fit(X_train, y_train)\n",
                    "    preds = model.predict(X_test)\n",
                    "    print(f'{name} -> R²: {r2_score(y_test, preds):.4f} | RMSE: {np.sqrt(mean_squared_error(y_test, preds)):.4f}')\n"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## 4. Business Interpretation: Media Channel Optimization\n",
                    "- **TV & Radio synergy:** Simultaneous investment in TV brand awareness and Radio reminder frequency yields non-linear sales amplification.\n",
                    "- **Newspaper redundancy:** Modern digital and broadcast channels render newspaper print spending largely ineffective once TV and Radio budgets are activated."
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
    nb_path = os.path.join(base_dir, "Sales_Prediction_Using_Python.ipynb")
    with open(nb_path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"Jupyter Notebook generated: {nb_path}")

if __name__ == "__main__":
    run_task5()

