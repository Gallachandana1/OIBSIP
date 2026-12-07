# DataAnalytics-L1-CleaningData — Industrial Data Cleansing & Quality Assurance Pipeline

> **Oasis Infobyte — SIP (Internship Program)**  
> **Track:** Data Analytics  
> **Level:** Level 1  
> **Task 3:** Cleaning Data  
> **Intern Name:** Galla Chandana  
> **College:** Sri Venkateswara College of Engineering and Technology (SVCET), Chittoor  

---

## 📌 Project Overview
A production-grade, automated data cleaning and quality engineering pipeline taking a raw, corrupt enterprise customer transaction dataset and transforming it into an analysis-ready database adhering to data governance standards.

---

## 🚀 How to Run
```bash
python data_cleaning_pipeline.py
```

---

## 🛠️ Tech Stack & Methods
* **Language:** Python 3.13
* **Libraries:** `pandas`, `numpy`, `re`
* **Techniques:**
  * Deduplication & Primary Key Integrity
  * Casing Normalization & Regex String Stripping
  * Inconsistent Multi-Format Date Parsing (`ISO-8601`)
  * Domain-Specific Missing Value Imputation (Median, Mode, Conditional)
  * Outlier Winsorization via Interquartile Range (IQR) Rule
  * Automated `assert` Test Suite Validation

---

## 📋 Comprehensive Audit Summary
Detailed Before vs. After results are compiled in [`reports/data_cleaning_audit_report.md`](reports/data_cleaning_audit_report.md):

* **Initial Dirty Dataset:** 1,260 rows with 60 duplicates, 770 null cells, non-standardized currencies (`$1,450.00`), negative values, and extreme outliers (Age: 999).
* **Final Production Dataset:** 1,200 rows with **0 null values**, **0 duplicate records**, verified integer ages (18–100), clean `float64` currency, and standardized geographic mappings.

---

## 🎥 LinkedIn Video Demo Guidelines
1. **Title Card (First 2 Seconds):**
   * **Full Name:** Galla Chandana
   * **Assigned Track:** Data Analytics
   * **Task Title:** Level 1 - Task 3: Professional Data Cleaning & QA Pipeline
2. **Walkthrough Content:**
   * Open `data_cleaning_pipeline.py` and run it in the terminal.
   * Point out the Initial Data Quality Report in the terminal showing null counts and duplicates.
   * Highlight the 8 systematic cleaning steps and show the assertion test passes (`✓ ALL ASSERTION CHECKS PASSED`).
   * Show `reports/data_cleaning_audit_report.md` with the Before vs. After comparison table.
3. **LinkedIn Tags:** Tag **@Oasis Infobyte** with `#oasisinfobyte #dataanalytics #datacleaning #python #pandas #dataquality #internship`.

