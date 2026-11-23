"""
Model Training & Evaluation Pipeline for Sentiment Analysis
============================================================
Trains, tunes, and evaluates multiple NLP models on the processed reviews dataset.
Saves the best-performing pipeline, vectorizer, model artifacts, and evaluation metrics.
"""

import os
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_recall_fscore_support,
    classification_report, confusion_matrix
)

def train_and_evaluate():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "data", "processed", "reviews_cleaned.csv")
    models_dir = os.path.join(base_dir, "models")
    os.makedirs(models_dir, exist_ok=True)

    print(f"Loading processed dataset from {data_path}...")
    df = pd.read_csv(data_path)
    df = df.dropna(subset=["cleaned_text", "sentiment"])

    # Use python lists to ensure 100% compatibility across pandas versions and scikit-learn
    X = df["cleaned_text"].astype(str).tolist()
    y = df["sentiment"].astype(str).tolist()

    # Stratified Train/Test Split (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"Dataset split: {len(X_train)} training samples, {len(X_test)} test samples.")

    # Feature Engineering: TF-IDF Vectorizer
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        max_features=5000,
        sublinear_tf=True
    )
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # Models to benchmark
    candidate_models = {
        "Multinomial Naive Bayes": MultinomialNB(alpha=0.5),
        "Logistic Regression": LogisticRegression(max_iter=1000, C=1.5, random_state=42),
        "Linear SVM (SGD Log-Loss)": SGDClassifier(loss="log_loss", penalty="l2", alpha=1e-4, max_iter=1000, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=120, max_depth=25, random_state=42)
    }

    results = {}
    fitted_models = {}

    print("\n--- Training and Benchmarking Candidate Models ---")
    for name, model in candidate_models.items():
        print(f"Training {name}...")
        model.fit(X_train_vec, y_train)
        y_pred = model.predict(X_test_vec)

        acc = accuracy_score(y_test, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average="weighted")
        
        report = classification_report(y_test, y_pred, output_dict=True)
        cm = confusion_matrix(y_test, y_pred, labels=["Negative", "Neutral", "Positive"])

        results[name] = {
            "accuracy": round(float(acc), 4),
            "precision": round(float(precision), 4),
            "recall": round(float(recall), 4),
            "f1_score": round(float(f1), 4),
            "classification_report": report,
            "confusion_matrix": cm.tolist()
        }
        fitted_models[name] = model

        print(f" -> Accuracy: {acc*100:.2f}% | Precision: {precision:.4f} | Recall: {recall:.4f} | F1: {f1:.4f}")

    # Determine Best Model based on F1-Score
    best_name = max(results.keys(), key=lambda k: results[k]["f1_score"])
    best_model = fitted_models[best_name]
    best_metrics = results[best_name]

    print(f"\nWinner: {best_name} with F1-Score of {best_metrics['f1_score']}")

    # Build an integrated scikit-learn Pipeline
    full_pipeline = Pipeline([
        ("tfidf", vectorizer),
        ("classifier", best_model)
    ])

    # Save artifacts
    pipeline_path = os.path.join(models_dir, "sentiment_pipeline.pkl")
    vectorizer_path = os.path.join(models_dir, "tfidf_vectorizer.pkl")
    best_model_path = os.path.join(models_dir, "best_model.pkl")
    comparison_path = os.path.join(models_dir, "model_comparison.json")
    metrics_path = os.path.join(models_dir, "metrics.json")

    joblib.dump(full_pipeline, pipeline_path)
    joblib.dump(vectorizer, vectorizer_path)
    joblib.dump(best_model, best_model_path)

    with open(comparison_path, "w") as f:
        json.dump(results, f, indent=4)

    summary_metrics = {
        "best_model_name": best_name,
        "classes": ["Negative", "Neutral", "Positive"],
        "accuracy": best_metrics["accuracy"],
        "precision": best_metrics["precision"],
        "recall": best_metrics["recall"],
        "f1_score": best_metrics["f1_score"],
        "confusion_matrix": best_metrics["confusion_matrix"],
        "class_report": best_metrics["classification_report"]
    }
    with open(metrics_path, "w") as f:
        json.dump(summary_metrics, f, indent=4)

    print("\nSaved models and metrics to disk.")

    # Generate Model Comparison Chart
    names = list(results.keys())
    accs = [results[m]["accuracy"] * 100 for m in names]
    f1s = [results[m]["f1_score"] * 100 for m in names]

    x = np.arange(len(names))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 5))
    rects1 = ax.bar(x - width/2, accs, width, label='Accuracy (%)', color='#2563eb')
    rects2 = ax.bar(x + width/2, f1s, width, label='F1-Score (%)', color='#10b981')

    ax.set_ylabel('Percentage (%)')
    ax.set_title('NLP Capstone: Sentiment Model Benchmark Comparison', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=15, ha="right")
    ax.set_ylim(0, 110)
    ax.legend(loc='lower right')
    ax.grid(axis='y', linestyle='--', alpha=0.5)

    for rect in rects1 + rects2:
        height = rect.get_height()
        ax.annotate(f'{height:.1f}%',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9)

    plt.tight_layout()
    comparison_img_path = os.path.join(models_dir, "model_comparison.png")
    plt.savefig(comparison_img_path, dpi=300)
    plt.close()
    print(f"Saved comparison plot to: {comparison_img_path}")

    # Generate Confusion Matrix Chart for Best Model
    cm = np.array(best_metrics["confusion_matrix"])
    labels = ["Negative", "Neutral", "Positive"]

    fig, ax = plt.subplots(figsize=(6, 5))
    cax = ax.matshow(cm, cmap=plt.cm.Blues, alpha=0.85)

    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(x=j, y=i, s=str(cm[i, j]), va='center', ha='center', size='large', weight='bold')

    fig.colorbar(cax)
    ax.set_xticklabels([''] + labels)
    ax.set_yticklabels([''] + labels)
    plt.xlabel('Predicted Label', fontsize=11, fontweight='bold')
    plt.ylabel('True Label', fontsize=11, fontweight='bold')
    plt.title(f'Confusion Matrix: {best_name}', fontsize=12, fontweight='bold', pad=15)
    plt.tight_layout()

    cm_img_path = os.path.join(models_dir, "confusion_matrix.png")
    plt.savefig(cm_img_path, dpi=300)
    plt.close()
    print(f"Saved confusion matrix plot to: {cm_img_path}")

if __name__ == "__main__":
    train_and_evaluate()
