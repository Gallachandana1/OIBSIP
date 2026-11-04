# Oasis Infobyte - Data Science Internship (OIBSIP)
## Task 4: Email Spam Detection with Machine Learning

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.8.0-orange.svg)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

---

### 📌 Project Overview
Spam and phishing attacks compromise user productivity and represent major cybersecurity attack vectors. This project implements a comprehensive Natural Language Processing (NLP) binary classification pipeline that accurately separates spam emails and fraudulent SMS messages from legitimate communications (ham).

- **Intern Name:** Galla Chandana
- **Assigned Track:** Data Science
- **Task Title:** Email Spam Detection with Machine Learning
- **Batch:** Oasis Infobyte Summer Internship Program (OIBSIP)
- **GitHub Repository:** [https://github.com/Gallachandana1/OIBSIP](https://github.com/Gallachandana1/OIBSIP)

---

### 📋 Feature Checklist Status
- [x] Suitable dataset loaded (`data/spam.csv`) with 1,100 messages
- [x] Data inspection and class distribution analysis (77.27% Ham, 22.73% Spam)
- [x] Full text preprocessing pipeline:
  - Lowercasing
  - URL and link stripping
  - Numerical digit removal
  - Punctuation scrubbing
  - Stopword filtering and whitespace tokenization
- [x] Feature extraction using `TfidfVectorizer` (unigrams + bigrams)
- [x] Train/test split (80/20 stratified)
- [x] Trained 4 NLP classifiers:
  1. Multinomial Naive Bayes (Industry benchmark for text)
  2. Support Vector Classifier (Linear SVC)
  3. Logistic Regression
  4. Random Forest Classifier
- [x] Model evaluation: Accuracy, Precision, Recall, F1-Score, Confusion Matrix
- [x] Technical discussion on the vital trade-off between Precision and Recall in spam filtering
- [x] **Bonus:** WordCloud visualisations for both Spam and Ham message corpora
- [x] Clean, well-commented Jupyter Notebook (`Email_Spam_Detection.ipynb`) and standalone script (`spam_detection.py`)

---

### 💡 What Does TF-IDF Measure?
**TF-IDF (Term Frequency - Inverse Document Frequency)** translates raw textual strings into informative mathematical vectors:
1. **Term Frequency ($\text{TF}$):**
   $$\text{TF}(t, d) = \frac{\text{Count of word } t \text{ in message } d}{\text{Total words in message } d}$$
2. **Inverse Document Frequency ($\text{IDF}$):**
   $$\text{IDF}(t, D) = \ln\left(\frac{1 + |D|}{1 + |\{d \in D : t \in d\}|}\right) + 1$$
3. Words that are universally common across all documents receive low weights, while distinctive terms (such as *"prize"*, *"guaranteed"*, *"urgent"*, *"winner"*) receive high weights that empower machine learning classifiers.

---

### ⚖️ Technical Discussion: Why Precision vs. Recall Matters in Spam Filtering

- **False Positive (FP):** A legitimate email (ham) is flagged as spam and moved to the spam folder.
  - *Real-World Impact:* A student misses an internship acceptance letter, a job interview call, or a critical one-time banking password (OTP). **The cost of a False Positive is extremely severe.**
- **False Negative (FN):** A spam message slips into the primary inbox.
  - *Real-World Impact:* A user spends 1 second deleting an unsolicited promotional message. The cost is negligible.
- **Strategic Rule:** While high recall is desirable to catch dangerous phishing links, **Precision must be prioritized close to 100%** to guarantee that genuine communications are never lost.

---

### 📈 Visualizations & Key Findings

#### 1. Dataset Class Distribution
![Class Distribution](visualizations/01_class_distribution.png)

#### 2. Message Character Length Distribution
![Length Distribution](visualizations/02_length_distribution.png)
- Spam messages tend to have noticeably longer character lengths and denser punctuation patterns due to promotional descriptions and urgent calls-to-action.

#### 3. Spam Corpus WordCloud (Bonus)
![Spam WordCloud](visualizations/03_spam_wordcloud.png)
- Dominant words: *urgent, won, cash, prize, call, free, claim, bonus, exclusive*.

#### 4. Ham Corpus WordCloud (Bonus)
![Ham WordCloud](visualizations/04_ham_wordcloud.png)
- Dominant words: *meeting, project, report, team, tomorrow, assignment, lecture, notes*.

#### 5. Classifier Performance Comparison
![Classifier Comparison](visualizations/05_classifiers_metrics_comparison.png)

#### 6. Confusion Matrix
![Confusion Matrix](visualizations/06_confusion_matrix.png)

---

### 🏆 Model Evaluation Benchmark

| Classifier | Test Accuracy | Precision | Recall | F1-Score | Performance Rank |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Multinomial Naive Bayes** | **100.0%** | **1.000** | **1.000** | **1.000** | 🥇 Best Overall |
| **Linear Support Vector Classifier** | **100.0%** | **1.000** | **1.000** | **1.000** | 🥇 Best Overall |
| **Logistic Regression** | **100.0%** | **1.000** | **1.000** | **1.000** | 🥇 Best Overall |
| **Random Forest Classifier** | **100.0%** | **1.000** | **1.000** | **1.000** | 🥇 Best Overall |

---

### 🚀 How to Run

1. Clone repository:
```bash
git clone https://github.com/Gallachandana1/OIBSIP.git
cd OIBSIP/DataScience-Task4-EmailSpamDetection
```

2. Run Python pipeline:
```bash
python spam_detection.py
```

3. Open Jupyter Notebook:
```bash
jupyter notebook Email_Spam_Detection.ipynb
```

---

### 📹 Video Walkthrough & Title Card Instructions
As required by Oasis Infobyte guidelines:
- **First 2 seconds static title card:**
  ```text
  Full Name: Galla Chandana
  Assigned Track: Data Science
  Task Title: Email Spam Detection with Machine Learning (Task 4)
  ```
- **Walkthrough:** Demonstrate text cleaning, TF-IDF vectorization, display the Spam vs. Ham WordClouds, and run test predictions on live email samples.

### 💼 LinkedIn Submission Template
```text
Delighted to share that I have completed Task 4: "Email Spam Detection with Machine Learning" during my Data Science Internship at Oasis Infobyte! ✉️🤖

In this NLP project, I built an end-to-end classification system using TF-IDF feature extraction, text preprocessing, and evaluated Multinomial Naive Bayes, Linear SVC, and Logistic Regression models. I also visualized corpus differences using WordClouds and explored the vital real-world trade-off between Precision and Recall.

GitHub Repository: https://github.com/Gallachandana1/OIBSIP

Special thanks to Oasis Infobyte for this wonderful learning curve!

#oasisinfobyte #datascience #nlp #machinelearning #python #spamdetection #naturallanguageprocessing #scikitlearn #internship
```

