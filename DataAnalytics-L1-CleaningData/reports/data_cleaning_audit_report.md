# Data Quality & Cleaning Audit Report

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Data Analytics | Level 1 Task 3  
> **Analyst:** Galla Chandana  
> **Date:** 2026-11-04  

---

## 1. Executive Summary
This report documents the systematic end-to-end data cleansing pipeline applied to the customer transaction dataset. The dataset was audited for missingness, type mismatches, range anomalies, duplicates, and outliers.

---

## 2. Before vs. After Pipeline Comparison

| Metric / Dimension | Raw Dirty Dataset | Cleaned Production Dataset | Improvement / Resolution |
| :--- | :---: | :---: | :--- |
| **Total Rows** | 1260 | 1200 | Removed 60 duplicate rows |
| **Null Values (Total)** | 770 | 0 | 100% handled via Domain Imputation |
| **Duplicate Records** | 60 | 0 | Enforced primary key uniqueness |
| **Date Formatting** | 5 mixed formats + corrupt strings | Standard ISO-8601 (`YYYY-MM-DD`) | Parsed with `format='mixed'`, coerced errors |
| **Currency Formats** | Strings (`$1,450.00`, negative) | Clean `float64` numeric | Regex strip, negative value rejection |
| **Categorical Casing** | Mixed casing, whitespace | Normalized title & uppercase | Standardized abbreviations (NYC $\to$ New York) |
| **Extreme Outliers** | Age = 999, Order = \$50,000 | Realistic ranges (Age: 18–100, Orders $\le$ \$3444.25) | Applied IQR (Interquartile Range) Winsorization |

---

## 3. Data Cleansing Strategies Applied
1. **Deduplication:** Dropped exact duplicates and standardized order indices.
2. **Text Normalization:** Stripped leading/trailing whitespace and consolidated inconsistent naming conventions (e.g., `NYC`, `NY`, `NEW YORK` merged to `New York`).
3. **Date Unification:** Handled multiple date format structures using `pd.to_datetime(format='mixed', errors='coerce')` with forward/backward fill continuity.
4. **Domain Imputation:**
   * `Age`: Imputed missing entries using dataset **Median** (34 years) to prevent outlier skewing.
   * `Quantity`: Imputed missing entries using dataset **Mode** (1.0).
   * `OrderAmount`: Imputed missing entries based on **City-specific Median spend**.
5. **IQR Winsorization:** Capped extreme financial anomalies at the 1.5 $\times$ IQR boundary (\$3444.25) to maintain distribution stability for predictive modeling.
6. **Automated Assertion Suite:** Implemented Python `assert` statements guaranteeing zero nulls, non-negative amounts, and adherence to physical constraints.
