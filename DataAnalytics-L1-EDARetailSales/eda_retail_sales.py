"""
Exploratory Data Analysis (EDA) on Retail Sales Data
Track: Data Analytics | Level 1 Task 1
Oasis Infobyte — SIP
Author: Galla Chandana
"""

import os
import sys

# Ensure UTF-8 output on Windows console
if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set aesthetics
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.edgecolor'] = '#cbd5e1'
plt.rcParams['axes.linewidth'] = 0.8

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
VIZ_DIR = os.path.join(BASE_DIR, "visualizations")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(VIZ_DIR, exist_ok=True)

CSV_PATH = os.path.join(DATA_DIR, "retail_sales.csv")

def generate_dataset_if_not_exists():
    if os.path.exists(CSV_PATH):
        return pd.read_csv(CSV_PATH, parse_dates=['Date'])

    np.random.seed(42)
    n_records = 2500

    categories = {
        'Electronics': ['Wireless Headphones', 'Smart Watch', 'Bluetooth Speaker', 'Mechanical Keyboard', '4K Monitor'],
        'Clothing': ['Cotton Casual Shirt', 'Denim Jeans', 'Athletic Hoodie', 'Running Shoes', 'Winter Jacket'],
        'Home & Kitchen': ['Air Fryer', 'Espresso Machine', 'Non-Stick Cookware', 'Blender Mixer', 'Robotic Vacuum'],
        'Beauty & Health': ['Skin Serum', 'Organic Shampoo', 'Sunscreen SPF 50', 'Electric Toothbrush', 'Facial Moisturizer']
    }

    dates = pd.date_range(start='2024-01-01', end='2024-12-31', periods=n_records)
    # Shuffle dates
    shuffled_dates = np.random.choice(dates, size=n_records, replace=False)

    data = []
    for i in range(n_records):
        trans_id = f"TXN-{10001 + i}"
        date = shuffled_dates[i]
        cust_id = f"CUST-{np.random.randint(1001, 1600)}"
        gender = np.random.choice(['Female', 'Male'], p=[0.53, 0.47])
        age = int(np.random.normal(36, 12))
        age = max(18, min(70, age))

        category = np.random.choice(list(categories.keys()), p=[0.32, 0.28, 0.22, 0.18])
        product = np.random.choice(categories[category])

        base_prices = {
            'Electronics': (40, 250),
            'Clothing': (25, 95),
            'Home & Kitchen': (35, 180),
            'Beauty & Health': (15, 65)
        }
        low_p, high_p = base_prices[category]
        unit_price = round(np.random.uniform(low_p, high_p), 2)
        qty = np.random.choice([1, 2, 3, 4, 5], p=[0.55, 0.25, 0.12, 0.05, 0.03])
        total = round(unit_price * qty, 2)
        payment = np.random.choice(['Credit Card', 'UPI / NetBanking', 'Debit Card', 'Cash on Delivery'], p=[0.42, 0.35, 0.15, 0.08])

        data.append([trans_id, date, cust_id, gender, age, category, product, qty, unit_price, total, payment])

    df = pd.DataFrame(data, columns=[
        'Transaction_ID', 'Date', 'Customer_ID', 'Gender', 'Age', 
        'Category', 'Product_Name', 'Quantity', 'Price_Per_Unit', 'Total_Amount', 'Payment_Method'
    ])
    df = df.sort_values('Date').reset_index(drop=True)
    df.to_csv(CSV_PATH, index=False)
    print(f"Generated synthetic retail sales dataset with {len(df)} records at: {CSV_PATH}")
    return df

def run_eda():
    print("=" * 70)
    print(" OASIS INFOBYTE SIP — DATA ANALYTICS LEVEL 1 TASK 1: RETAIL SALES EDA ")
    print("                   Analyst: Galla Chandana                           ")
    print("=" * 70)

    df = generate_dataset_if_not_exists()
    df['Date'] = pd.to_datetime(df['Date'])

    # 1. Initial Inspection
    print("\n--- 1. DATASET STRUCTURE & TYPES ---")
    print(f"Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print(df.info())
    print("\nMissing Values Check:")
    print(df.isnull().sum())

    # 2. Descriptive Statistics
    num_cols = ['Age', 'Quantity', 'Price_Per_Unit', 'Total_Amount']
    print("\n--- 2. DESCRIPTIVE STATISTICS FOR NUMERICAL ATTRIBUTES ---")
    desc = df[num_cols].describe().T
    desc['median'] = df[num_cols].median()
    desc['mode'] = [df[col].mode()[0] for col in num_cols]
    print(desc[['mean', 'std', 'min', 'median', 'mode', 'max']])

    # Feature Engineering
    df['Month'] = df['Date'].dt.strftime('%b')
    df['Month_Num'] = df['Date'].dt.month
    df['Quarter'] = df['Date'].dt.to_period('Q').astype(str)

    age_bins = [17, 25, 35, 50, 75]
    age_labels = ['18–25 (Gen Z)', '26–35 (Millennials)', '36–50 (Gen X)', '51+ (Boomers)']
    df['Age_Group'] = pd.cut(df['Age'], bins=age_bins, labels=age_labels)

    # 3. Visualization 1: Time Series Monthly & Quarterly Sales
    print("\nGenerating Chart 1: Monthly & Quarterly Sales Trends...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    monthly_rev = df.groupby(['Month_Num', 'Month'])['Total_Amount'].sum().reset_index().sort_values('Month_Num')
    ax1.plot(monthly_rev['Month'], monthly_rev['Total_Amount'], marker='o', color='#0284c7', linewidth=2.5, markersize=7)
    ax1.set_title("Monthly Revenue Trajectory (2024)", fontsize=12, fontweight='bold', pad=10)
    ax1.set_ylabel("Revenue ($)", fontsize=10)
    ax1.tick_params(axis='x', rotation=45)
    for i, txt in enumerate(monthly_rev['Total_Amount']):
        ax1.annotate(f"${txt:,.0f}", (monthly_rev['Month'].iloc[i], txt), textcoords="offset points", xytext=(0, 7), ha='center', fontsize=8)

    quarterly_rev = df.groupby('Quarter')['Total_Amount'].sum()
    bars = ax2.bar(quarterly_rev.index, quarterly_rev.values, color=['#38bdf8', '#818cf8', '#6366f1', '#4f46e5'], width=0.55)
    ax2.set_title("Quarterly Revenue Distribution", fontsize=12, fontweight='bold', pad=10)
    ax2.set_ylabel("Revenue ($)", fontsize=10)
    for bar in bars:
        h = bar.get_height()
        ax2.annotate(f"${h:,.0f}", xy=(bar.get_x() + bar.get_width() / 2, h), xytext=(0, 4), textcoords="offset points", ha='center', fontsize=9, fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "01_monthly_quarterly_sales_trends.png"), dpi=300)
    plt.close()

    # 4. Visualization 2: Customer Demographics
    print("Generating Chart 2: Customer Demographics Analysis...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    gender_counts = df['Gender'].value_counts()
    ax1.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', colors=['#ec4899', '#0ea5e9'], startangle=140, explode=(0.04, 0))
    ax1.set_title("Gender Breakdown of Customer Base", fontsize=12, fontweight='bold', pad=10)

    age_rev = df.groupby('Age_Group')['Total_Amount'].agg(['sum', 'count']).reset_index()
    sns.barplot(data=age_rev, x='Age_Group', y='sum', palette='Blues_r', ax=ax2)
    ax2.set_title("Total Revenue by Age Demographics", fontsize=12, fontweight='bold', pad=10)
    ax2.set_ylabel("Total Spend ($)", fontsize=10)
    ax2.set_xlabel("Age Cohort", fontsize=10)
    for i, v in enumerate(age_rev['sum']):
        ax2.text(i, v + 2000, f"${v:,.0f}", ha='center', fontsize=9, fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "02_customer_demographics.png"), dpi=300)
    plt.close()

    # 5. Visualization 3: Product Analysis
    print("Generating Chart 3: Product Analysis & Category Revenue...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    top10_prod = df.groupby('Product_Name')['Total_Amount'].sum().sort_values(ascending=False).head(10)
    sns.barplot(x=top10_prod.values, y=top10_prod.index, palette='viridis', ax=ax1)
    ax1.set_title("Top 10 Best-Selling Products by Revenue", fontsize=12, fontweight='bold', pad=10)
    ax1.set_xlabel("Revenue ($)", fontsize=10)

    cat_rev = df.groupby('Category')['Total_Amount'].sum().sort_values(ascending=False)
    ax2.pie(cat_rev, labels=cat_rev.index, autopct='%1.1f%%', colors=['#6366f1', '#06b6d4', '#10b981', '#f59e0b'], startangle=90)
    ax2.set_title("Revenue Contribution by Category", fontsize=12, fontweight='bold', pad=10)

    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "03_top10_products_revenue_by_category.png"), dpi=300)
    plt.close()

    # 6. Visualization 4: Correlation Matrix Heatmap
    print("Generating Chart 4: Correlation Matrix Heatmap...")
    fig, ax = plt.subplots(figsize=(8, 6))
    corr = df[num_cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".3f", linewidths=0.8, ax=ax, cbar_kws={'label': 'Pearson Correlation'})
    ax.set_title("Numerical Feature Correlation Matrix", fontsize=12, fontweight='bold', pad=12)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "04_correlation_matrix_heatmap.png"), dpi=300)
    plt.close()

    # 7. Visualization 5: Payment Method & Basket Size
    print("Generating Chart 5: Payment Method & Basket Size...")
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.boxplot(data=df, x='Payment_Method', y='Total_Amount', palette='Set2', ax=ax)
    ax.set_title("Transaction Value Distribution by Payment Method", fontsize=12, fontweight='bold', pad=10)
    ax.set_ylabel("Order Value ($)", fontsize=10)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "05_payment_method_distribution.png"), dpi=300)
    plt.close()

    print("\n✓ Successfully generated and saved all 5 analytical visualizations to 'visualizations/' directory.")

if __name__ == "__main__":
    run_eda()
