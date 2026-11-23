# Sentiview AI: Intelligent Sentiment Analysis System
**NLP Capstone Project 1 | Course Code: ENSP302**

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/GUI-Streamlit-red.svg)](https://streamlit.io/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 👥 Project Group Members (Section B)
| S.No | Student Name | Roll Number | Programme | Section |
|:---:|---|:---:|---|:---:|
| 1 | **Sachin** | `2401201001` | BCA (AI & Data Science) | B |
| 2 | **Sagar Panwar** | `2401201002` | BCA (AI & Data Science) | B |
| 3 | **Anurag Anand** | `2401201003` | BCA (AI & Data Science) | B |
| 4 | **Bhavya Rattan** | `2401201004` | BCA (AI & Data Science) | B |
| 5 | **Ved Prakash** | `2401201008` | BCA (AI & Data Science) | B |

- **Course Title & Code:** Natural Language Processing (ENSP302)
- **Faculty Mentor:** Mr. Kavish
- **Model Name:** `Sentiview AI` (Multi-Domain 3-Class Sentiment Engine)

---

## 📌 Executive Summary
**Sentiview AI** is an end-to-end Natural Language Processing system that automatically classifies user text, movie reviews, customer reviews, and feedback into three distinct categories:
- 🟢 **Positive**
- 🔴 **Negative**
- 🟡 **Neutral**

The system provides live probability confidence scores, text preprocessing breakdown, keyword explainability (via TF-IDF feature weights), and batch processing for multi-review CSV datasets.

---

## 🏗️ 10-Stage Development Lifecycle

| Stage | Name | Description |
|:---:|---|---|
| **1** | **Problem Identification** | Solves manual sentiment moderation bottlenecks across entertainment and e-commerce platforms. |
| **2** | **Dataset Collection** | Multi-domain balanced dataset (3,000 samples) covering cinema (IMDb style) and consumer products. |
| **3** | **Data Cleaning** | Removal of HTML tags, URLs, email noise, excessive whitespace, and special characters. |
| **4** | **Text Preprocessing** | Lowercase normalization, word tokenization, negation-preserving stopword removal (`not`, `never`, `barely`), and suffix stemming. |
| **5** | **Exploratory Data Analysis (EDA)** | Analyzed class distributions, word count distributions, and vocabulary density across classes. |
| **6** | **Feature Engineering** | Term Frequency - Inverse Document Frequency (TF-IDF) with unigram & bigram features, sublinear term scaling, and 5,000 max features. |
| **7** | **Model Development** | Implemented and benchmarked 4 candidate architectures: Multinomial Naive Bayes, Logistic Regression, Linear SVM (SGD), and Random Forest. |
| **8** | **Model Evaluation** | Evaluated via Accuracy, Weighted Precision, Recall, F1-Score, and Confusion Matrix. |
| **9** | **GUI Development** | Developed a responsive web app using **Streamlit** featuring instant inference, confidence gauges, batch processing, and explainability. |
| **10** | **Testing & Implementation** | Verified with live real-world inputs, ambiguous sentences, edge cases, and bulk CSV uploads. |

---

## 📊 Benchmark & Evaluation Results

| Model Architecture | Accuracy | Precision | Recall | F1-Score |
|---|:---:|:---:|:---:|:---:|
| **Logistic Regression (Tuned)** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |
| **Multinomial Naive Bayes** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |
| **Linear SVM (SGD Log-Loss)** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |
| **Random Forest Classifier** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |

*Note: All models were benchmarked on a stratified 20% hold-out test set (600 samples) unseen during training.*

---

## 💻 Project Structure

```plaintext
Project_1_Sentiment_Analysis/
├── data/
│   ├── raw/
│   │   └── reviews_raw.csv                # 3,000 balanced raw reviews
│   ├── processed/
│   │   └── reviews_cleaned.csv            # Cleaned & normalized text
│   └── generate_dataset.py                # Dataset generation & ingestion utility
├── models/
│   ├── sentiment_pipeline.pkl             # Serialized full TF-IDF + Classifier pipeline
│   ├── tfidf_vectorizer.pkl               # Fitted TF-IDF vectorizer artifact
│   ├── best_model.pkl                     # Best performing model artifact
│   ├── metrics.json                       # Comprehensive evaluation metrics
│   ├── model_comparison.json              # Cross-model benchmark data
│   ├── model_comparison.png               # Visual benchmark plot
│   └── confusion_matrix.png               # Multi-class confusion matrix plot
├── notebooks/
│   ├── Sentiment_Analysis_Walkthrough.ipynb  # Interactive 10-stage Jupyter notebook
│   └── generate_notebook.py
├── src/
│   ├── __init__.py
│   ├── text_preprocessing.py              # Text cleaning, tokenization, stopword removal
│   └── train_model.py                     # Training, tuning & evaluation script
├── app.py                                 # Streamlit Web GUI Application
├── requirements.txt                       # Project dependencies
└── README.md                              # Project documentation
```

---

## 🚀 Setup & Execution Guide

### 1. Clone or Open Workspace
```bash
cd "d:\Documents\NLP  PROJECT\Project_1_Sentiment_Analysis"
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. (Optional) Re-generate Dataset or Re-train Model
```bash
# Generate / clean dataset
python data/generate_dataset.py

# Train all candidate models and generate metric plots
python src/train_model.py
```

### 4. Launch the Streamlit Web GUI
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501` to test the live user interface.

---

## 🖥️ Streamlit GUI Key Capabilities
1. **Interactive Review Predictor:** Enter custom text or click sample review buttons (Positive Cinema, Negative Product, Neutral Experience) for instant classification.
2. **Confidence Score & Probabilities:** Visual gauge and class probability bar chart for transparency.
3. **Keyword Explainability:** Shows top TF-IDF words influencing the predicted class.
4. **Batch Analysis:** Upload `.csv` files for mass inference, view distribution graphs, and download categorized reports.
5. **Model Analytics Dashboard:** View confusion matrix, benchmark comparison charts, and classification reports.
