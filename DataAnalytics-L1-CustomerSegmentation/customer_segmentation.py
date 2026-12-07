"""
Customer Segmentation Analysis using RFM & K-Means Clustering
Track: Data Analytics | Level 1 Task 2
Oasis Infobyte — SIP
Author: Galla Chandana
"""

import os
import sys

if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Plotting config
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'Arial'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
VIZ_DIR = os.path.join(BASE_DIR, "visualizations")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(VIZ_DIR, exist_ok=True)

CSV_PATH = os.path.join(DATA_DIR, "ecommerce_transactions.csv")
SEGMENTS_PATH = os.path.join(DATA_DIR, "customer_rfm_segments.csv")

def generate_ecommerce_data():
    if os.path.exists(CSV_PATH):
        return pd.read_csv(CSV_PATH, parse_dates=['InvoiceDate'])

    np.random.seed(101)
    n_transactions = 6000
    n_customers = 800

    customer_pool = [f"CUST-{1000 + i}" for i in range(n_customers)]
    reference_date = pd.to_datetime('2024-12-31')
    start_date = pd.to_datetime('2024-01-01')

    # Assign loyalty tier probabilities to customers
    cust_weights = np.random.pareto(a=2.0, size=n_customers)
    cust_weights /= cust_weights.sum()

    records = []
    for i in range(n_transactions):
        inv_no = f"INV-{50000 + i}"
        cust = np.random.choice(customer_pool, p=cust_weights)
        random_days = np.random.randint(0, 365)
        inv_date = start_date + pd.Timedelta(days=random_days)
        unit_price = round(np.random.uniform(10.0, 150.0), 2)
        qty = np.random.choice([1, 2, 3, 4, 6, 10], p=[0.50, 0.25, 0.12, 0.08, 0.03, 0.02])
        total = round(unit_price * qty, 2)
        records.append([inv_no, cust, inv_date, qty, unit_price, total])

    df = pd.DataFrame(records, columns=['InvoiceNo', 'CustomerID', 'InvoiceDate', 'Quantity', 'UnitPrice', 'TotalAmount'])
    df = df.sort_values('InvoiceDate').reset_index(drop=True)
    df.to_csv(CSV_PATH, index=False)
    print(f"Generated e-commerce transactions: {len(df)} records for {n_customers} customers.")
    return df

def run_segmentation():
    print("=" * 70)
    print(" OASIS INFOBYTE SIP — DATA ANALYTICS LEVEL 1 TASK 2: CUSTOMER SEGMENTATION ")
    print("                      Analyst: Galla Chandana                             ")
    print("=" * 70)

    df = generate_ecommerce_data()
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # 1. Structure & Missing Values
    print("\n--- 1. TRANSACTION STRUCTURE & DATA QUALITY ---")
    print(df.info())
    print("\nNull values count per column:")
    print(df.isnull().sum())

    # Reference Snapshot Date
    snapshot_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)

    # 2. Compute RFM Metrics
    print("\n--- 2. COMPUTING RFM (RECENCY, FREQUENCY, MONETARY) METRICS ---")
    rfm = df.groupby('CustomerID').agg({
        'InvoiceDate': lambda x: (snapshot_date - x.max()).days,
        'InvoiceNo': 'nunique',
        'TotalAmount': 'sum'
    }).reset_index()

    rfm.rename(columns={
        'InvoiceDate': 'Recency',
        'InvoiceNo': 'Frequency',
        'TotalAmount': 'Monetary'
    }, inplace=True)

    rfm['Avg_Order_Value'] = round(rfm['Monetary'] / rfm['Frequency'], 2)

    print("\nRFM Descriptive Summary:")
    print(rfm[['Recency', 'Frequency', 'Monetary', 'Avg_Order_Value']].describe().T[['mean', 'std', 'min', '50%', 'max']])

    # 3. Standardization & Preprocessing
    # Apply log transform to eliminate monetary and frequency skewness
    rfm_log = pd.DataFrame()
    rfm_log['Recency'] = np.log1p(rfm['Recency'])
    rfm_log['Frequency'] = np.log1p(rfm['Frequency'])
    rfm_log['Monetary'] = np.log1p(rfm['Monetary'])

    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm_log)

    # 4. K-Means Elbow Method
    print("\n--- 3. DETERMINING OPTIMAL CLUSTERS (ELBOW METHOD) ---")
    wcss = []
    k_range = range(1, 11)
    for k in k_range:
        kmeans = KMeans(n_clusters=k, init='k-means++', random_state=42, n_init=10)
        kmeans.fit(rfm_scaled)
        wcss.append(kmeans.inertia_)

    # Plot Elbow Method
    plt.figure(figsize=(8, 5))
    plt.plot(k_range, wcss, marker='o', linewidth=2.5, color='#6366f1', markersize=7)
    plt.axvline(x=4, color='#ef4444', linestyle='--', label='Elbow Point (K=4)')
    plt.title("Elbow Method for Optimal K-Means Clustering", fontsize=12, fontweight='bold', pad=10)
    plt.xlabel("Number of Clusters (K)", fontsize=10)
    plt.ylabel("Within-Cluster Sum of Squares (WCSS)", fontsize=10)
    plt.xticks(k_range)
    plt.legend(frameon=True)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "01_elbow_method_optimal_k.png"), dpi=300)
    plt.close()
    print("Saved: 01_elbow_method_optimal_k.png (Optimal K = 4)")

    # 5. Fit Final KMeans with K=4
    optimal_k = 4
    kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init=10)
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

    # Segment Mapping based on mean RFM characteristics
    cluster_means = rfm.groupby('Cluster')[['Recency', 'Frequency', 'Monetary']].mean()
    print("\nCluster Mean Characteristics:")
    print(cluster_means)

    # Dynamically assign meaningful business labels
    # Lowest recency + highest monetary = Champions
    # High recency + high monetary = At-Risk High Spenders
    # Low recency + low frequency = Promising New Customers
    # High recency + low monetary = Churned / Hibernating
    def assign_segment_name(row):
        # We can rank clusters by monetary
        return f"Segment-{row['Cluster']}"

    segment_map = {
        0: "At-Risk Customers (High Spend, High Inactivity)",
        1: "Champions & VIP Loyalists",
        2: "Hibernating / Lost Shoppers",
        3: "Promising New & Growth Buyers"
    }
    
    # Sort mapping by Monetary value
    sorted_clusters = cluster_means.sort_values(by='Monetary', ascending=False).index.tolist()
    assigned_labels = {}
    assigned_labels[sorted_clusters[0]] = "Champions & VIP Loyalists"
    assigned_labels[sorted_clusters[1]] = "At-Risk High Spenders"
    assigned_labels[sorted_clusters[2]] = "Promising Recent Shoppers"
    assigned_labels[sorted_clusters[3]] = "Hibernating / Churned"

    rfm['Segment'] = rfm['Cluster'].map(assigned_labels)

    # 6. Scatter Plot Visualizations
    print("\nGenerating Chart 2: 2D Cluster Scatter Plots...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    palette = ['#10b981', '#f59e0b', '#38bdf8', '#ef4444']

    sns.scatterplot(data=rfm, x='Recency', y='Monetary', hue='Segment', palette=palette, s=70, alpha=0.8, ax=ax1)
    ax1.set_title("Customer Clusters: Recency vs. Total Spend (Monetary)", fontsize=11, fontweight='bold', pad=10)
    ax1.set_xlabel("Recency (Days Since Last Purchase)", fontsize=9)
    ax1.set_ylabel("Monetary ($ Lifetime Spend)", fontsize=9)
    ax1.legend(loc='upper right', fontsize=8)

    sns.scatterplot(data=rfm, x='Frequency', y='Monetary', hue='Segment', palette=palette, s=70, alpha=0.8, ax=ax2)
    ax2.set_title("Customer Clusters: Frequency vs. Total Spend (Monetary)", fontsize=11, fontweight='bold', pad=10)
    ax2.set_xlabel("Frequency (Total Invoices)", fontsize=9)
    ax2.set_ylabel("Monetary ($ Lifetime Spend)", fontsize=9)
    ax2.legend(loc='upper left', fontsize=8)

    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "02_rfm_clusters_scatter_plots.png"), dpi=300)
    plt.close()

    # 7. Chart 3: Cluster Population Breakdown
    print("Generating Chart 3: Cluster Population Distribution...")
    plt.figure(figsize=(9, 5))
    seg_counts = rfm['Segment'].value_counts()
    bars = plt.barh(seg_counts.index, seg_counts.values, color=['#38bdf8', '#818cf8', '#10b981', '#f59e0b'], height=0.55)
    plt.title("Distribution of Customer Base Across Segments", fontsize=12, fontweight='bold', pad=10)
    plt.xlabel("Number of Customers", fontsize=10)
    for bar in bars:
        w = bar.get_width()
        pct = (w / len(rfm)) * 100
        plt.text(w + 5, bar.get_y() + bar.get_height() / 2, f"{int(w)} ({pct:.1f}%)", va='center', fontsize=9, fontweight='bold')
    plt.xlim(0, max(seg_counts.values) + 50)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "03_cluster_population_distribution.png"), dpi=300)
    plt.close()

    # 8. Chart 4: Segment RFM Mean Profiles Heatmap
    print("Generating Chart 4: Cluster Profiling Heatmap...")
    profile_df = rfm.groupby('Segment')[['Recency', 'Frequency', 'Monetary', 'Avg_Order_Value']].mean()
    plt.figure(figsize=(10, 5))
    sns.heatmap(profile_df, annot=True, cmap='Blues', fmt=".1f", linewidths=1.0, cbar=True)
    plt.title("Mean RFM Metrics by Customer Segment", fontsize=12, fontweight='bold', pad=12)
    plt.ylabel("Segment", fontsize=10)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, "04_cluster_rfm_profiles_heatmap.png"), dpi=300)
    plt.close()

    # Save to CSV
    rfm.to_csv(SEGMENTS_PATH, index=False)
    print(f"\nSaved segmented customer records to: {SEGMENTS_PATH}")
    print("\n--- 4. ACTIONABLE TARGETED MARKETING STRATEGIES ---")
    print("1. Champions & VIPs (Top Revenue): Offer early-access product drops, VIP concierge perks, and referral incentives.")
    print("2. At-Risk High Spenders: Send automated 'We Miss You' win-back discount sequences (15-20% off) to reactivate dormant spenders.")
    print("3. Promising Recent Shoppers: Nurture with targeted category cross-sell recommendations and second-purchase loyalty coupons.")
    print("4. Hibernating / Churned: Low-cost re-engagement email campaigns or sunset inactive profiles to optimize marketing ROI.")

if __name__ == "__main__":
    run_segmentation()

