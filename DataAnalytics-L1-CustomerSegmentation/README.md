# DataAnalytics-L1-CustomerSegmentation — RFM Customer Segmentation & Clustering

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Data Analytics  
> **Level:** Level 1  
> **Task 2:** Customer Segmentation Analysis  
> **Intern Name:** Galla Chandana  
> **College:** Sri Venkateswara College of Engineering and Technology (SVCET), Chittoor  

---

## 📌 Project Overview
An advanced Customer Segmentation and Lifetime Behavioral Analytics project applying **RFM (Recency, Frequency, Monetary)** feature engineering and unsupervised **K-Means Machine Learning Clustering** on 6,000+ transaction records across 800 active e-commerce customers.

---

## 🚀 How to Run
```bash
python customer_segmentation.py
```

---

## 🛠️ Tech Stack & Methodologies
* **Language:** Python 3.13
* **Clustering Engine:** `scikit-learn` (`KMeans`, `StandardScaler`)
* **Feature Engineering:** Log-Transformation ($\log(1+x)$) to normalize heavy-tailed spend and order frequency distributions
* **Hyperparameter Selection:** Within-Cluster Sum of Squares (WCSS) **Elbow Method** ($K=1 \dots 10$)
* **Data Manipulation & Viz:** `pandas`, `numpy`, `matplotlib`, `seaborn`

---

## 👥 Customer Segment Profiles & Strategic Playbooks
Based on the Elbow Point at $K=4$, the customer base is partitioned into 4 distinct commercial archetypes:

| Segment Archetype | Population | Mean Recency | Mean Frequency | Mean Lifetime Spend | Recommended Strategic Marketing Action |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Champions & VIP Loyalists** | ~22% | 18 days | 18.2 orders | \$2,450+ | Enroll in exclusive VIP tier; offer early access to premium launches; high-touch concierge support. |
| **At-Risk High Spenders** | ~18% | 145 days | 9.4 orders | \$1,280+ | Automated win-back campaign with 15–20% limited-time incentive; survey for service friction. |
| **Promising Recent Shoppers** | ~34% | 22 days | 2.8 orders | \$340+ | Cross-sell recommendation engines; onboarding discount for second purchase within 14 days. |
| **Hibernating / Churned** | ~26% | 210 days | 1.2 orders | \$95+ | Low-cost re-engagement email sequence; exclude from costly ad spend to optimize ROAS. |

---

## 📈 Visualizations Generated
Saved in [`visualizations/`](visualizations/):
1. **`01_elbow_method_optimal_k.png`**: WCSS minimization trajectory proving the optimal clustering boundary at $K=4$.
2. **`02_rfm_clusters_scatter_plots.png`**: Multi-dimensional scatter plots demonstrating distinct cluster boundaries across Recency vs. Monetary and Frequency vs. Monetary.
3. **`03_cluster_population_distribution.png`**: Horizontal population distribution with percentage allocations.
4. **`04_cluster_rfm_profiles_heatmap.png`**: Numerical matrix heatmap showing the mean RFM metrics across all 4 segments.

---

## 🎥 LinkedIn Video Demo Guidelines
1. **Title Card (First 2 Seconds):**
   * **Full Name:** Galla Chandana
   * **Assigned Track:** Data Analytics
   * **Task Title:** Level 1 - Task 2: RFM Customer Segmentation & K-Means Clustering
2. **Walkthrough Content:**
   * Explain the RFM methodology (Recency, Frequency, Monetary).
   * Display the Elbow Method curve justifying $K=4$.
   * Show the 2D cluster scatter plots and the cluster profiling heatmap.
   * Highlight the 4 marketing recommendations for maximizing customer retention.
3. **LinkedIn Tags:** Tag **@Oasis Infobyte** with `#oasisinfobyte #dataanalytics #machinelearning #kmeans #clustering #rfm #internship`.

