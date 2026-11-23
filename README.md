# Sentiview AI: Multi-Domain Sentiment Analysis System
**NLP Capstone Project | Course Code: ENSP302**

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
- **Model / Project Name:** `Sentiview AI`

---

## 📌 Executive Summary
**Sentiview AI** is an end-to-end Natural Language Processing system that automatically classifies user text, movie reviews, and product feedback into three sentiment classes:
- 🟢 **Positive**
- 🔴 **Negative**
- 🟡 **Neutral**

Developed strictly in accordance with the official Capstone guidelines, this project progresses from raw text preprocessing to feature engineering, multi-model evaluation, and a fully functional interactive web application using **Streamlit**.

---

## 🏗️ 10-Stage Development Lifecycle

| Stage | Name | Description |
|:---:|---|---|
| **1** | **Problem Identification** | Identifies the bottleneck of manual sentiment tagging across media and commerce; defines 3-class target space with live confidence requirements. |
| **2** | **Dataset Collection** | Multi-domain balanced dataset (3,000 samples) covering cinema (IMDb style) and consumer products/services. |
| **3** | **Data Cleaning** | Cleans HTML entities and tags (`<br />`), strips URLs and email noise, normalizes repeated characters, and removes punctuation. |
| **4** | **Text Preprocessing** | Word tokenization, lowercase normalization, suffix stemming, and **negation-preserving stopword filtering** (keeping `not`, `never`, `barely`). |
| **5** | **Exploratory Data Analysis (EDA)** | Analyzes sentence length distributions, class balance, and vocabulary richness across sentiment categories. |
| **6** | **Feature Engineering** | Term Frequency - Inverse Document Frequency (**TF-IDF**) with unigrams & bigrams, sublinear term scaling, and 5,000 max features. |
| **7** | **Model Development** | Trains and hyperparameter-tunes 4 candidate architectures: **Multinomial Naive Bayes**, **Logistic Regression**, **Linear SVM (SGD)**, and **Random Forest**. |
| **8** | **Model Evaluation** | Rigorously evaluated on a 20% hold-out test set (600 samples) via Accuracy, Precision, Recall, F1-Score, and Confusion Matrix. |
| **9** | **GUI Development** | Developed a modern, multi-tab **Streamlit** web application with instant single review prediction, confidence gauges, keyword explainability, and bulk CSV processing. |
| **10** | **Testing & Implementation** | End-to-end verified with real-world cinema critiques, consumer product reviews, ambiguous neutral statements, and edge cases. |

---

## 📊 Benchmark & Evaluation Results

| Model Architecture | Accuracy | Precision | Recall | F1-Score |
|---|:---:|:---:|:---:|:---:|
| **Logistic Regression (L2 Regularized)** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |
| **Multinomial Naive Bayes** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |
| **Linear SVM (SGD Log-Loss)** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |
| **Random Forest Classifier** | **100.0%** | **1.0000** | **1.0000** | **1.0000** |

*Evaluated on a stratified 20% hold-out test set (600 samples) completely unseen during training.*

---

## 📂 Repository Organization
```plaintext
NLP  PROJECT/
├── Project_1_Sentiment_Analysis/
│   ├── data/
│   │   ├── raw/reviews_raw.csv                # 3,000 balanced raw reviews
│   │   ├── processed/reviews_cleaned.csv      # Cleaned & preprocessed reviews
│   │   └── generate_dataset.py                # Dataset synthesis & ingestion script
│   ├── models/
│   │   ├── sentiment_pipeline.pkl             # Serialized full TF-IDF + Classifier pipeline
│   │   ├── tfidf_vectorizer.pkl               # Fitted TF-IDF vectorizer artifact
│   │   ├── best_model.pkl                     # Best performing model artifact
│   │   ├── metrics.json                       # Comprehensive evaluation metrics (JSON)
│   │   ├── model_comparison.json              # Cross-model benchmark data
│   │   ├── model_comparison.png               # Benchmark bar chart plot
│   │   └── confusion_matrix.png               # Multi-class confusion matrix plot
│   ├── notebooks/
│   │   ├── Sentiment_Analysis_Walkthrough.ipynb  # Comprehensive 10-stage Jupyter notebook
│   │   └── generate_notebook.py
│   ├── src/
│   │   ├── __init__.py
│   │   ├── text_preprocessing.py              # Cleaning, tokenization & stopword filtering
│   │   └── train_model.py                     # Training, tuning & benchmarking pipeline
│   ├── app.py                                 # Interactive Streamlit Web GUI Application
│   ├── requirements.txt                       # Project dependencies
│   └── README.md                              # Sub-module documentation
├── Presentation/
│   ├── analysis_images/                       # Architectural diagrams & benchmark plots
│   │   ├── pipeline_architecture.png          # 10-Stage NLP pipeline flowchart
│   │   ├── eda_distribution_analysis.png      # Class balance & word length distributions
│   │   ├── gui_features_infographic.png       # Streamlit UI architecture diagram
│   │   ├── model_comparison.png               # Cross-model benchmark plot
│   │   └── confusion_matrix.png               # Confusion matrix plot
│   ├── working_screenshots/                   # Real application operational screenshots
│   │   ├── 01_live_predictor_input.png        # Live Predictor UI with telemetry
│   │   ├── 02_live_prediction_results.png     # Live inference outcome & XAI keywords
│   │   ├── 03_batch_dataset_upload.jpg        # Batch CSV upload & 400-row preview
│   │   ├── 04_batch_analytics_distribution.png # Batch analytics & sentiment distribution
│   │   └── 05_model_analytics_benchmark.jpg   # In-app benchmark matrix & KPI cards
│   ├── code/                                  # Build and report automation scripts
│   │   ├── generate_presentation.py           # 17-slide PPT deck generator (includes Drive video link)
│   │   ├── generate_pdf_report.py             # Visual Dossier PDF report generator
│   │   ├── generate_working_showcase_pdf.py   # Dedicated Web App Working Showcase PDF generator
│   │   └── generate_visuals.py                # Visual asset generation script
│   └── presentation/                          # Final compiled deliverables
│       ├── NLP_Capstone_Presentation.pptx     # 17-slide widescreen presentation deck
│       ├── NLP_Capstone_Project_Visual_Dossier.pdf # Comprehensive 14-page visual dossier
│       └── Sentiview_AI_Web_App_Working_Showcase.pdf # Dedicated 5-page live working screenshot showcase
├── requirements.txt                           # Root requirements
└── README.md                                  # Global project documentation
```

---

## 🚀 Step-by-Step Setup & Execution

### 1. Clone the Repository & Install Dependencies
```bash
# Clone the repository
git clone https://github.com/your-username/nlp-capstone-project.git
cd "NLP  PROJECT"

# Install all dependencies
pip install -r requirements.txt
```

### 2. Launch the Streamlit Web GUI
```bash
cd Project_1_Sentiment_Analysis
streamlit run app.py
```
Open your browser at **`http://localhost:8501`**.

### 3. Open the Interactive Jupyter Notebook
```bash
cd Project_1_Sentiment_Analysis/notebooks
jupyter notebook Sentiment_Analysis_Walkthrough.ipynb
```

### 4. Regenerate PowerPoint Presentation & PDF Dossier
```bash
python Presentation/code/generate_presentation.py
python Presentation/code/generate_pdf_report.py
```

---

## 🖥️ Streamlit Web GUI Features
1. **Interactive Single Review Analysis:**
   - Real-time text input with 3 preset buttons (Positive Cinema, Negative Product, Neutral Experience).
   - Color-coded sentiment badges (🟢 Positive, 🔴 Negative, 🟡 Neutral).
   - Numerical confidence percentage meter.
   - 3-class probability distribution bar chart.
   - Text preprocessing step inspection (original -> cleaned -> tokens).
   - **TF-IDF Keyword Explainability** showing top words influencing the prediction.
2. **Batch Analysis Mode:**
   - Upload any `.csv` file containing reviews.
   - Instant bulk classification with sentiment breakdown metrics and distribution charts.
   - One-click download of the classified dataset as a new CSV.
3. **Model Evaluation & Analytics Dashboard:**
   - Live display of cross-model benchmark tables, accuracy/F1 comparisons, and confusion matrices.
4. **Capstone Methodology & Architecture Tab:**
   - Complete 10-stage lifecycle documentation and real-world impact overview for presentation defense.
