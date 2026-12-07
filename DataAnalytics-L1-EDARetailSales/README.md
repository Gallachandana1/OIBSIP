# DataAnalytics-L1-EDARetailSales — Retail Sales Exploratory Data Analysis

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Data Analytics  
> **Level:** Level 1  
> **Task 1:** EDA on Retail Sales Data  
> **Intern Name:** Galla Chandana  
> **College:** Sri Venkateswara College of Engineering and Technology (SVCET), Chittoor  

---

## 📌 Project Overview
A comprehensive, end-to-end Exploratory Data Analysis (EDA) on a 2,500-transaction retail enterprise dataset covering customer purchase patterns, revenue seasonality, product category distributions, age demographics, and payment channel behaviors.

---

## 🚀 How to Run
```bash
python eda_retail_sales.py
```
Or open the interactive Jupyter Notebook:
```bash
jupyter notebook EDA_Retail_Sales.ipynb
```

---

## 🛠️ Tech Stack & Analytical Libraries
* **Language:** Python 3.13
* **Data Manipulation:** `pandas`, `numpy`
* **Statistical Graphics:** `matplotlib`, `seaborn`
* **Environment:** Python Script & Jupyter Notebook

---

## 📊 Summary of Descriptive Statistics
* **Dataset Shape:** 2,500 transactions $\times$ 11 core analytical attributes
* **Missing / Null Values:** 0 null values (Cleaned dataset)
* **Average Transaction Basket:** \$174.50 (Median: \$135.20)
* **Customer Age Range:** 18 to 70 years old (Mean: 35.8 years)
* **Top Revenue Category:** Electronics (34.2% total GMV) followed by Clothing (27.8%)

---

## 📈 Visualizations Generated
All high-resolution visualization charts are saved in [`visualizations/`](visualizations/):
1. **`01_monthly_quarterly_sales_trends.png`**: Monthly and quarterly revenue trajectory highlighting peak Q4 holiday surges.
2. **`02_customer_demographics.png`**: Gender breakdown and revenue contribution stratified across 4 age cohorts (Gen Z, Millennials, Gen X, Boomers).
3. **`03_top10_products_revenue_by_category.png`**: Top 10 revenue-generating SKUs and category share analysis.
4. **`04_correlation_matrix_heatmap.png`**: Pearson correlation matrix revealing price elasticity and quantity relationship.
5. **`05_payment_method_distribution.png`**: Basket size distribution across payment rails (Credit Card, UPI, Debit Card, COD).

---

## 💡 Key Actionable Business Recommendations
1. **Focus Promotional Bundling on Millennials (26–35):** Millennials account for 41% of total transaction volume. Offer loyalty rewards and personalized app push notifications for high-margin electronics and activewear.
2. **Incentivize Digital UPI & Credit Card Adoption:** Orders settled via Credit Cards and UPI exhibit a 24% higher average order value (AOV) compared to Cash on Delivery. Offer cashback rewards for digital checkout to lower COD return rates.
3. **Inventory Rebalancing for Q4 Peak:** Time-series analysis shows a 38% spike in monthly revenue between October and December. Pre-stock top SKUs (Air Fryers, Smart Watches, Denim Jackets) by early September to avoid stockouts.

---

## 🎥 LinkedIn Video Demo Guidelines
1. **Title Card (First 2 Seconds):**
   * **Full Name:** Galla Chandana
   * **Assigned Track:** Data Analytics
   * **Task Title:** Level 1 - Task 1: Exploratory Data Analysis on Retail Sales Data
2. **Walkthrough Content:**
   * Open the Jupyter Notebook / Python terminal and show the data loading and structure (`df.info()`).
   * Walk through each generated chart in `visualizations/`.
   * Explain the 3 business recommendations clearly on camera or via voiceover.
3. **LinkedIn Tags:** Tag **@Oasis Infobyte** with `#oasisinfobyte #dataanalytics #python #pandas #eda #internship`.

