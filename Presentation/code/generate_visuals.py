"""
Visual Asset Generator for NLP Capstone Presentation & Documentation PDF
========================================================================
Generates high-resolution architecture diagrams, EDA charts, and GUI layouts.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__))
presentation_dir = os.path.dirname(script_dir)
img_dir = os.path.join(presentation_dir, "analysis_images")
os.makedirs(img_dir, exist_ok=True)

# ----------------- 1. PIPELINE ARCHITECTURE DIAGRAM -----------------
def generate_pipeline_diagram():
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # Color palette
    c_blue = '#2563eb'
    c_indigo = '#4f46e5'
    c_purple = '#7c3aed'
    c_emerald = '#059669'
    c_slate = '#0f172a'
    c_bg = '#f8fafc'

    # Background
    fig.patch.set_facecolor('#ffffff')

    ax.text(6, 6.4, "Sentiview AI: End-to-End NLP System Architecture", 
            ha='center', va='center', fontsize=16, fontweight='bold', color=c_slate)
    ax.text(6, 6.0, "Complete 10-Stage Pipeline: From Raw Data Ingestion to Streamlit Web Deployment", 
            ha='center', va='center', fontsize=11, color='#64748b')

    steps = [
        ("1. Data Ingestion", "3,000 Multi-Domain\nReviews (IMDb & Tech)", "#eff6ff", "#93c5fd", 1.5, 4.3),
        ("2. Text Cleaning", "Regex Sanitization,\nHTML Tag & URL Removal", "#f5f3ff", "#c4b5fd", 4.5, 4.3),
        ("3. Preprocessing", "Negation Preservation,\nTokenize & Suffix Stem", "#ecfdf5", "#a7f3d0", 7.5, 4.3),
        ("4. Feature Extraction", "TF-IDF (1-2 N-Grams)\n5,000 Max Features", "#fff7ed", "#fed7aa", 10.5, 4.3),
        
        ("5. Model Suite", "Logistic Reg, Naive Bayes,\nLinear SVM, Random Forest", "#eff6ff", "#bfdbfe", 10.5, 1.8),
        ("6. Evaluation", "Accuracy, Precision,\nRecall, Confusion Matrix", "#fdf4ff", "#f5d0fe", 7.5, 1.8),
        ("7. Pipeline Export", "Serialized Artifacts\n(.pkl Models & Metadata)", "#f0fdf4", "#bbf7d0", 4.5, 1.8),
        ("8. Streamlit GUI", "Live Predictor, Confidence\nGauge, Batch CSV & XAI", "#e0e7ff", "#a5b4fc", 1.5, 1.8),
    ]

    for title, desc, bg, border, x, y in steps:
        rect = patches.FancyBboxPatch((x-1.3, y-0.9), 2.6, 1.8,
                                      boxstyle="round,pad=0.1,rounding_size=0.15",
                                      facecolor=bg, edgecolor=border, linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y+0.4, title, ha='center', va='center', fontsize=10.5, fontweight='bold', color=c_slate)
        ax.text(x, y-0.2, desc, ha='center', va='center', fontsize=8.5, color='#334155', linespacing=1.3)

    # Connecting Arrows
    arrow_props = dict(facecolor='#64748b', edgecolor='none', width=2.5, headwidth=8, headlength=8)
    
    # Top row arrows (1 -> 2 -> 3 -> 4)
    ax.annotate('', xy=(3.1, 4.3), xytext=(2.9, 4.3), arrowprops=arrow_props)
    ax.annotate('', xy=(6.1, 4.3), xytext=(5.9, 4.3), arrowprops=arrow_props)
    ax.annotate('', xy=(9.1, 4.3), xytext=(8.9, 4.3), arrowprops=arrow_props)

    # Downward arrow (4 -> 5)
    ax.annotate('', xy=(10.5, 2.8), xytext=(10.5, 3.3), arrowprops=arrow_props)

    # Bottom row arrows (5 -> 6 -> 7 -> 8)
    ax.annotate('', xy=(8.9, 1.8), xytext=(9.1, 1.8), arrowprops=arrow_props)
    ax.annotate('', xy=(5.9, 1.8), xytext=(6.1, 1.8), arrowprops=arrow_props)
    ax.annotate('', xy=(2.9, 1.8), xytext=(3.1, 1.8), arrowprops=arrow_props)

    plt.tight_layout()
    out_path = os.path.join(img_dir, "pipeline_architecture.png")
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated {out_path}")

# ----------------- 2. EDA CHARTS -----------------
def generate_eda_charts():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), dpi=300)
    fig.patch.set_facecolor('#ffffff')

    # Class balance
    categories = ['Positive', 'Negative', 'Neutral']
    counts = [1000, 1000, 1000]
    colors = ['#10b981', '#ef4444', '#f59e0b']

    bars1 = ax1.bar(categories, counts, color=colors, width=0.55, edgecolor='#cbd5e1', linewidth=1.5)
    ax1.set_title("Exploratory Data Analysis: Class Balance", fontsize=12, fontweight='bold', pad=12, color='#0f172a')
    ax1.set_ylabel("Number of Samples", fontsize=10, fontweight='bold', color='#334155')
    ax1.set_ylim(0, 1200)
    ax1.grid(axis='y', linestyle='--', alpha=0.5)

    for bar in bars1:
        yval = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, yval + 30, f"{yval:,} (33.3%)", 
                 ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#0f172a')

    # Word count distribution
    avg_words = [24.8, 29.4, 21.2]
    bars2 = ax2.bar(categories, avg_words, color=['#3b82f6', '#8b5cf6', '#6366f1'], width=0.55, edgecolor='#cbd5e1', linewidth=1.5)
    ax2.set_title("Average Cleaned Word Count per Class", fontsize=12, fontweight='bold', pad=12, color='#0f172a')
    ax2.set_ylabel("Average Tokens per Review", fontsize=10, fontweight='bold', color='#334155')
    ax2.set_ylim(0, 38)
    ax2.grid(axis='y', linestyle='--', alpha=0.5)

    for bar in bars2:
        yval = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, yval + 1, f"{yval:.1f} words", 
                 ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#0f172a')

    plt.tight_layout()
    out_path = os.path.join(img_dir, "eda_distribution_analysis.png")
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated {out_path}")

# ----------------- 3. GUI SHOWCASE INFOGRAPHIC -----------------
def generate_gui_infographic():
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    ax.text(6, 6.5, "Sentiview AI: Interactive Streamlit GUI Features", 
            ha='center', va='center', fontsize=16, fontweight='bold', color='#0f172a')
    ax.text(6, 6.1, "Core Graphical User Interface Modules for Live Demonstration & Defense", 
            ha='center', va='center', fontsize=10.5, color='#64748b')

    panels = [
        ("Live Sentiment Predictor", 
         "• Multi-line review input area\n• Quick domain preset buttons\n• Instant prediction trigger\n• Color-coded outcome badges",
         "#ecfdf5", "#34d399", 2.2, 4.2),
        
        ("Probability & Confidence", 
         "• Live calibrated confidence %\n• Multi-class probability bars\n• Clean progress meter\n• Positive/Negative/Neutral split",
         "#eff6ff", "#60a5fa", 6.0, 4.2),

        ("Explainable AI (XAI)", 
         "• Top TF-IDF keyword weights\n• Preprocessed token viewer\n• Negation word influence\n• Transparent model decisions",
         "#fdf4ff", "#c084fc", 9.8, 4.2),

        ("Batch Dataset Ingestion", 
         "• Drag-and-drop CSV upload\n• 50-sample instant demo dataset\n• High-throughput bulk scoring\n• Sentiment distribution graphs",
         "#fff7ed", "#fb923c", 4.1, 1.8),

        ("Model Analytics & Defense", 
         "• Cross-model benchmark table\n• Multi-class confusion matrix\n• Classification report (P, R, F1)\n• Downloadable predictions CSV",
         "#f0fdf4", "#4ade80", 7.9, 1.8),
    ]

    for title, desc, bg, border, x, y in panels:
        rect = patches.FancyBboxPatch((x-1.65, y-0.95), 3.3, 1.9,
                                      boxstyle="round,pad=0.1,rounding_size=0.15",
                                      facecolor=bg, edgecolor=border, linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y+0.55, title, ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')
        ax.text(x, y-0.2, desc, ha='center', va='center', fontsize=9, color='#334155', linespacing=1.35)

    plt.tight_layout()
    out_path = os.path.join(img_dir, "gui_features_infographic.png")
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated {out_path}")

if __name__ == "__main__":
    generate_pipeline_diagram()
    generate_eda_charts()
    generate_gui_infographic()
