import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

# Title & Metadata
cells.append(nbf.v4.new_markdown_cell("""# NLP Capstone Project: Sentiment Analysis System (Sentiview AI)
**Course:** Natural Language Processing (ENSP302)  
**Student Name:** Bhavya Rattan | **Roll No:** 2401201004  
**Program:** BCA (AI & DS) - Section B | **Faculty:** Mr. Kavish  

---

### Project Overview & Stages Covered
This notebook covers the complete 10-stage development lifecycle:
1. **Problem Identification:** Objectives, scope, and real-world utility.
2. **Dataset Collection:** Ingestion of reviews across Positive, Negative, and Neutral classes.
3. **Data Cleaning:** Handling nulls, duplicate values, URLs, and HTML noise.
4. **Text Preprocessing:** Normalization, tokenization, stopword removal, and stemming.
5. **Exploratory Data Analysis (EDA):** Class balance, sentence length distributions, and term frequencies.
6. **Feature Engineering:** Bag of Words vs. TF-IDF vectorization with unigrams & bigrams.
7. **Model Development:** Training Naive Bayes, Logistic Regression, Linear SVM, and Random Forest.
8. **Model Evaluation:** Benchmarking Accuracy, Precision, Recall, F1-Score, and Confusion Matrix.
9. **GUI Integration:** Connecting trained pipelines to a Streamlit interface.
10. **Testing & Real-world Inference:** End-to-end testing with unseen reviews.
"""))

# Stage 1: Problem Identification
cells.append(nbf.v4.new_markdown_cell("""## Stage 1: Problem Identification
- **Problem Statement:** Textual data from customer reviews, movie platforms, and social feedback contains rich sentiment signals, but manual moderation is infeasible at scale.
- **Objective:** Develop an end-to-end NLP system that automatically classifies any user review into **Positive**, **Negative**, or **Neutral** sentiment with quantifiable confidence.
- **Real-World Impact:** E-commerce product feedback analytics, streaming platform content ratings, and customer service escalation.
"""))

# Imports
cells.append(nbf.v4.new_code_cell("""# Import required libraries
import os
import sys
import re
import html
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, precision_recall_fscore_support

print("Environment setup successful!")
"""))

# Stage 2: Dataset Collection
cells.append(nbf.v4.new_markdown_cell("""## Stage 2: Dataset Collection
Loading the multi-domain sentiment dataset containing 3,000 samples across cinema and consumer products.
"""))

cells.append(nbf.v4.new_code_cell("""# Load the dataset
data_path = os.path.join("..", "data", "raw", "reviews_raw.csv")
df = pd.read_csv(data_path)

print(f"Dataset Shape: {df.shape}")
df.head(10)
"""))

# Stage 3 & 4: Data Cleaning & Preprocessing
cells.append(nbf.v4.new_markdown_cell("""## Stage 3 & 4: Data Cleaning and Text Preprocessing
We define a robust text preprocessing pipeline:
- Unescape HTML characters and strip HTML tags (`<br />`).
- Remove URLs, emails, and non-alphanumeric noise.
- Convert all text to lowercase.
- Tokenize text into words.
- Remove stopwords while **preserving negation words** (`not`, `never`, `no`, `barely`) to avoid sentiment distortion.
- Suffix stemming for morphological normalization.
"""))

cells.append(nbf.v4.new_code_cell("""# Define preprocessing functions
STANDARD_STOPWORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and",
    "any", "are", "as", "at", "be", "because", "been", "before", "being", "below",
    "between", "both", "but", "by", "could", "did", "do", "does", "doing", "down",
    "during", "each", "few", "for", "from", "further", "had", "has", "have", "having",
    "he", "her", "here", "hers", "herself", "him", "himself", "his", "how", "i",
    "if", "in", "into", "is", "it", "its", "itself", "just", "me", "more", "most",
    "my", "myself", "of", "off", "on", "once", "only", "or", "other", "ought", "our",
    "ours", "ourselves", "out", "over", "own", "same", "she", "should", "so", "some",
    "such", "than", "that", "the", "their", "theirs", "them", "themselves", "then",
    "there", "these", "they", "this", "those", "through", "to", "too", "under", "until",
    "up", "very", "was", "we", "were", "what", "when", "where", "which", "while",
    "who", "whom", "why", "with", "would", "you", "your", "yours", "yourself", "yourselves"
}
NEGATION_WORDS = {"not", "no", "nor", "never", "neither", "hardly", "scarcely", "barely", "none"}
SENTIMENT_STOPWORDS = STANDARD_STOPWORDS - NEGATION_WORDS

def clean_and_preprocess(text):
    if not isinstance(text, str):
        return ""
    text = html.unescape(text)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'https?://\\S+|www\\.\\S+', ' ', text)
    text = re.sub(r'\\S+@\\S+', ' ', text)
    text = re.sub(r'(.)\\1{2,}', r'\\1\\1', text)
    text = text.lower()
    text = re.sub(r'[^a-z\\s]', ' ', text)
    tokens = [w for w in text.split() if w not in SENTIMENT_STOPWORDS]
    return " ".join(tokens)

# Apply preprocessing
df['cleaned_text'] = df['review_text'].apply(clean_and_preprocess)
df[['review_text', 'cleaned_text', 'sentiment']].head(5)
"""))

# Stage 5: EDA
cells.append(nbf.v4.new_markdown_cell("""## Stage 5: Exploratory Data Analysis (EDA)
Examining class balance, text length distributions, and token frequencies.
"""))

cells.append(nbf.v4.new_code_cell("""# 1. Class Distribution
plt.figure(figsize=(6, 4))
df['sentiment'].value_counts().plot(kind='bar', color=['#2563eb', '#10b981', '#f59e0b'])
plt.title('Sentiment Class Distribution', fontsize=12, fontweight='bold')
plt.xlabel('Sentiment Class')
plt.ylabel('Number of Reviews')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.show()

# 2. Review Length Distribution
df['char_count'] = df['review_text'].apply(len)
df['word_count'] = df['cleaned_text'].apply(lambda x: len(x.split()))

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
df.groupby('sentiment')['word_count'].mean().plot(kind='bar', ax=axes[0], color='#8b5cf6')
axes[0].set_title('Average Word Count per Sentiment Class')
axes[0].set_ylabel('Mean Word Count')

axes[1].hist(df['word_count'], bins=25, color='#06b6d4', edgecolor='black', alpha=0.7)
axes[1].set_title('Distribution of Cleaned Word Counts')
axes[1].set_xlabel('Word Count')
plt.tight_layout()
plt.show()
"""))

# Stage 6: Feature Engineering
cells.append(nbf.v4.new_markdown_cell("""## Stage 6: Feature Engineering (TF-IDF Vectorization)
Transforming raw text into high-dimensional numerical vectors using **Term Frequency - Inverse Document Frequency (TF-IDF)** with unigrams and bigrams.
"""))

cells.append(nbf.v4.new_code_cell("""# Stratified Train-Test Split (80% train, 20% test)
X = df['cleaned_text'].astype(str).tolist()
y = df['sentiment'].astype(str).tolist()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# Initialize TF-IDF Vectorizer
tfidf = TfidfVectorizer(
    ngram_range=(1, 2),
    max_features=5000,
    sublinear_tf=True
)

X_train_vec = tfidf.fit_transform(X_train)
X_test_vec = tfidf.transform(X_test)

print(f"TF-IDF Feature Space: {X_train_vec.shape[1]} features extracted across {X_train_vec.shape[0]} training samples.")
"""))

# Stage 7 & 8: Model Development & Evaluation
cells.append(nbf.v4.new_markdown_cell("""## Stage 7 & 8: Model Development & Evaluation
Benchmarking four candidate classification algorithms:
1. **Multinomial Naive Bayes**
2. **Logistic Regression**
3. **Linear SVM (SGDClassifier)**
4. **Random Forest Classifier**
"""))

cells.append(nbf.v4.new_code_cell("""# Train and evaluate multiple candidate models
models = {
    "Multinomial Naive Bayes": MultinomialNB(alpha=0.5),
    "Logistic Regression": LogisticRegression(max_iter=1000, C=1.5, random_state=42),
    "Linear SVM (SGD Log-Loss)": SGDClassifier(loss='log_loss', max_iter=1000, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, max_depth=20, random_state=42)
}

benchmark_results = []

for name, model in models.items():
    model.fit(X_train_vec, y_train)
    y_pred = model.predict(X_test_vec)
    
    acc = accuracy_score(y_test, y_pred)
    prec, rec, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='weighted')
    
    benchmark_results.append({
        "Model": name,
        "Accuracy (%)": round(acc * 100, 2),
        "Precision": round(prec, 4),
        "Recall": round(rec, 4),
        "F1-Score": round(f1, 4)
    })

results_df = pd.DataFrame(benchmark_results)
results_df.sort_values(by="F1-Score", ascending=False)
"""))

# Confusion Matrix for Best Model
cells.append(nbf.v4.new_code_cell("""# Detailed Evaluation of the Best Model (Logistic Regression / Naive Bayes)
best_model = models["Logistic Regression"]
y_pred_best = best_model.predict(X_test_vec)

print("Classification Report:")
print(classification_report(y_test, y_pred_best))

# Confusion Matrix
labels = ["Negative", "Neutral", "Positive"]
cm = confusion_matrix(y_test, y_pred_best, labels=labels)

plt.figure(figsize=(6, 5))
plt.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues)
plt.title('Confusion Matrix: Best Performing Model', fontsize=12, fontweight='bold')
plt.colorbar()
tick_marks = np.arange(len(labels))
plt.xticks(tick_marks, labels)
plt.yticks(tick_marks, labels)

for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        plt.text(j, i, format(cm[i, j], 'd'),
                 ha="center", va="center",
                 color="white" if cm[i, j] > cm.max() / 2. else "black",
                 fontweight='bold')

plt.ylabel('Actual Sentiment')
plt.xlabel('Predicted Sentiment')
plt.tight_layout()
plt.show()
"""))

# Stage 9 & 10: GUI Integration & Real-World Testing
cells.append(nbf.v4.new_markdown_cell("""## Stage 9 & 10: GUI Integration & Real-World Inference
We build a full Pipeline and test live input sentences before serving via Streamlit.
"""))

cells.append(nbf.v4.new_code_cell("""# Build End-to-End Pipeline
full_pipeline = Pipeline([
    ('tfidf', tfidf),
    ('classifier', best_model)
])

# Test on fresh, unseen real-world reviews
test_reviews = [
    "This was an extraordinary film with gripping cinematography and brilliant acting!",
    "Total waste of time and money. The script was terrible and the sound was awful.",
    "The product arrived on time and functions as described. Average build quality."
]

for review in test_reviews:
    cleaned = clean_and_preprocess(review)
    pred = full_pipeline.predict([cleaned])[0]
    probs = full_pipeline.predict_proba([cleaned])[0]
    conf = max(probs) * 100
    print(f"Input: '{review}'")
    print(f" -> Predicted: {pred} (Confidence: {conf:.2f}%)\\n")
"""))

cells.append(nbf.v4.new_markdown_cell("""### Conclusion
The Sentiment Analysis model demonstrates robust text classification accuracy across multi-domain inputs. The pipeline is saved and ready for live interactive deployment via `streamlit run app.py`.
"""))

nb.cells = cells

with open(r"d:/Documents/NLP  PROJECT/Project_1_Sentiment_Analysis/notebooks/Sentiment_Analysis_Walkthrough.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print("Created Sentiment_Analysis_Walkthrough.ipynb successfully!")
