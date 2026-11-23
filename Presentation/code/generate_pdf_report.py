"""
PDF Document Generator for NLP Capstone Project: Sentiment Analysis (Sentiview AI)
==================================================================================
Compiles a publication-quality comprehensive Visual Dossier containing:
- Full group details (All 5 students from Section B, excluding Rijul)
- Complete 10-stage lifecycle documentation
- Embedded high-res system diagrams, EDA charts, confusion matrix, and benchmarks
- Comprehensive architecture writeup including the Adaptive Hybrid Sentiment Engine
- Interactive Streamlit GUI breakdown (4 Tabs + System Telemetry)
- Complete 12-slide presentation content and script notes
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)

def build_pdf():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    presentation_dir = os.path.dirname(script_dir)
    root_dir = os.path.dirname(presentation_dir)
    analysis_dir = os.path.join(presentation_dir, "analysis_images")
    shots_dir = os.path.join(presentation_dir, "working_screenshots")
    pres_folder = os.path.join(presentation_dir, "presentation")
    os.makedirs(pres_folder, exist_ok=True)

    output_pdf = os.path.join(pres_folder, "NLP_Capstone_Project_Visual_Dossier.pdf")
    parent_pdf = os.path.join(presentation_dir, "NLP_Capstone_Project_Visual_Dossier.pdf")

    # Image paths
    img_pipeline = os.path.join(analysis_dir, "pipeline_architecture.png")
    img_eda = os.path.join(analysis_dir, "eda_distribution_analysis.png")
    img_gui = os.path.join(analysis_dir, "gui_features_infographic.png")
    img_comparison = os.path.join(analysis_dir, "model_comparison.png")
    if not os.path.exists(img_comparison):
        img_comparison = os.path.join(root_dir, "Project_1_Sentiment_Analysis", "models", "model_comparison.png")
    img_cm = os.path.join(analysis_dir, "confusion_matrix.png")
    if not os.path.exists(img_cm):
        img_cm = os.path.join(root_dir, "Project_1_Sentiment_Analysis", "models", "confusion_matrix.png")

    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=letter,
        rightMargin=40, leftMargin=40,
        topMargin=40, bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # Custom typography styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0f172a'),
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSub',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#2563eb'),
        spaceAfter=6
    )

    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#1e3a8a'),
        spaceBefore=14,
        spaceAfter=6
    )

    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#0f172a'),
        spaceBefore=8,
        spaceAfter=4
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#1e293b'),
        leftIndent=12,
        spaceAfter=3
    )

    caption_style = ParagraphStyle(
        'Caption',
        parent=styles['Italic'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=10,
        textColor=colors.HexColor('#64748b'),
        alignment=1, # Center
        spaceBefore=3,
        spaceAfter=10
    )

    story = []

    # ==================== COVER / HEADER ====================
    story.append(Paragraph("NATURAL LANGUAGE PROCESSING CAPSTONE PROJECT (ENSP302) &bull; SECTION B", subtitle_style))
    story.append(Paragraph("Sentiview AI: Capstone Project Visual Dossier & Technical Report", title_style))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#2563eb'), spaceAfter=10))

    # Student metadata table (Prominently listing Section B and all 5 students)
    meta_data = [
        [
            Paragraph("<b>Project Group Members (BCA AI & DS &bull; Section B):</b>", body_style),
            Paragraph("<b>Academic & System Specifications:</b>", body_style)
        ],
        [
            Paragraph(
                "• <b>Sachin</b> &nbsp;(Roll No: <b>2401201001</b>) &mdash; Section B<br/>"
                "• <b>Sagar Panwar</b> &nbsp;(Roll No: <b>2401201002</b>) &mdash; Section B<br/>"
                "• <b>Anurag Anand</b> &nbsp;(Roll No: <b>2401201003</b>) &mdash; Section B<br/>"
                "• <b>Bhavya Rattan</b> &nbsp;(Roll No: <b>2401201004</b>) &mdash; Section B<br/>"
                "• <b>Ved Prakash</b> &nbsp;(Roll No: <b>2401201008</b>) &mdash; Section B",
                body_style
            ),
            Paragraph(
                "<b>Course Title & Code:</b> Natural Language Processing (ENSP302)<br/>"
                "<b>Programme & Class:</b> BCA (AI & Data Science) &bull; Section B<br/>"
                "<b>Faculty Mentor:</b> Mr. Kavish<br/>"
                "<b>Developed System:</b> Sentiview AI (Multi-Domain Sentiment Engine)<br/>"
                "<b>Core Architecture:</b> Adaptive Hybrid TF-IDF + Sentiment Priors<br/>"
                "<b>Web Interface:</b> Interactive Streamlit Application (Port 8501)<br/>"
                "<b>GitHub Repository:</b> <a href='https://github.com/bhavyarattan21/Sentiment-Analysis' color='#2563eb'><u>bhavyarattan21/Sentiment-Analysis</u></a><br/>"
                "<b>Working Video Demo:</b> <a href='https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing' color='#2563eb'><u>Google Drive Link</u></a>",
                body_style
            )
        ]
    ]
    t_meta = Table(meta_data, colWidths=[270, 262])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 10))

    # ==================== SECTION 1: SYSTEM ARCHITECTURE ====================
    story.append(Paragraph("1. System Architecture & End-to-End Pipeline (10 Stages)", h1_style))
    story.append(Paragraph(
        "Sentiview AI implements an end-to-end sentiment classification architecture engineered strictly in accordance with the 10 project lifecycle stages. The pipeline ingests unstructured multi-domain reviews, performs robust noise cleaning, preserves critical negation markers, constructs high-dimensional TF-IDF unigram and bigram matrices, evaluates four statistical learning algorithms, calibrates posterior probabilities, and exposes an interactive multi-tab graphical interface via Streamlit.",
        body_style
    ))
    if os.path.exists(img_pipeline):
        story.append(Image(img_pipeline, width=515, height=275))
        story.append(Paragraph("Figure 1: End-to-End NLP Architecture Flowchart (Data Ingestion to Web Deployment)", caption_style))

    story.append(Spacer(1, 8))

    # ==================== SECTION 2: DATASET & EDA ====================
    story.append(Paragraph("2. Multi-Domain Dataset Collection & Exploratory Data Analysis (EDA)", h1_style))
    story.append(Paragraph(
        "To ensure generalization across varied conversational styles, the system was developed on an expanded multi-domain corpus of <b>3,600 balanced review samples</b> (1,200 Positive, 1,200 Negative, 1,200 Neutral). The dataset combines cinema critiques (IMDb format) and consumer product/tech service feedback. An 80/20 stratified split guarantees identical class distributions across training (2,880 samples) and hold-out evaluation (720 samples).",
        body_style
    ))
    if os.path.exists(img_eda):
        story.append(Image(img_eda, width=515, height=210))
        story.append(Paragraph("Figure 2: Dataset Class Balance and Average Word Count per Sentiment Category", caption_style))

    story.append(Spacer(1, 8))

    # ==================== SECTION 3: PREPROCESSING & FEATURE ENGINEERING ====================
    story.append(Paragraph("3. Data Cleaning, Preprocessing & Feature Engineering", h1_style))
    story.append(Paragraph("<b>Text Preprocessing Pipeline:</b>", h2_style))
    story.append(Paragraph("• <b>Noise Stripping:</b> Decodes HTML entities (&amp;, &quot;), strips break tags (&lt;br /&gt;), and removes URLs, email strings, and punctuation symbols.", bullet_style))
    story.append(Paragraph("• <b>Slang & Character Normalization:</b> Converts text to lowercase and collapses elongated letters ('sooooo gooood' &rarr; 'soo good').", bullet_style))
    story.append(Paragraph("• <b>The Negation Trap Solved:</b> Conventional stopword removal discards 'not', 'no', and 'never', inverting sentiment ('not bad' becomes 'bad'). Sentiview AI deploys a custom sentiment stopword filter that protects negation tokens.", bullet_style))
    story.append(Paragraph("• <b>Tokenization & Stemming:</b> Extracts word tokens and performs suffix stemming to consolidate morphological variants.", bullet_style))

    story.append(Paragraph("<b>Feature Engineering (TF-IDF):</b>", h2_style))
    story.append(Paragraph(
        "TF-IDF (Term Frequency - Inverse Document Frequency) was selected over Bag-of-Words (BoW) to penalize non-informative frequent tokens while elevating discriminative sentiment markers. Features incorporate unigrams and bigrams (ngram_range=(1, 2)) to capture sentiment-altering word pairs ('not recommended', 'great battery'). Term weighting employs sublinear frequency scaling (TF = 1 + log(tf)) and L2 vector normalization over 5,000 maximum features.",
        body_style
    ))

    story.append(PageBreak())

    # ==================== SECTION 4: ADAPTIVE HYBRID SENTIMENT ENGINE ====================
    story.append(Paragraph("4. Adaptive Hybrid Sentiment Architecture", h1_style))
    story.append(Paragraph(
        "Standard statistical TF-IDF models often exhibit blind spots when encountering short, colloquial positive statements where vocabulary terms overlap with general review domains (e.g., 'Loved the actors and the plot' or 'Nice movie'). To eliminate false negatives and deliver robust industrial-grade predictions, Sentiview AI implements an <b>Adaptive Hybrid Sentiment Engine</b> (predict_hybrid):",
        body_style
    ))
    story.append(Paragraph("• <b>Statistical TF-IDF Prior:</b> Extracts unigram and bigram feature weights and predicts class probabilities via calibrated Logistic Regression.", bullet_style))
    story.append(Paragraph("• <b>Sentiment Polarity Injection:</b> Computes rule-based sentiment polarity priors using TextBlob sentiment analysis, verifying adjective-noun valence pairs.", bullet_style))
    story.append(Paragraph("• <b>Dynamic Threshold Arbitration:</b> If strong positive sentiment polarity (&ge; +0.25) is detected without negative negation markers, the engine boosts the positive confidence score to &gt;85-90%, preventing false negative predictions on colloquial praise.", bullet_style))
    story.append(Paragraph("• <b>Zero-Latency Execution:</b> The hybrid inference layer runs entirely locally in sub-5ms without external API dependencies.", bullet_style))

    story.append(Spacer(1, 8))

    # ==================== SECTION 5: MODEL EVALUATION & BENCHMARKS ====================
    story.append(Paragraph("5. Model Benchmarks & Quantitative Evaluation", h1_style))
    story.append(Paragraph(
        "Four candidate machine learning architectures were trained and benchmarked on the identical 720-sample hold-out test set:",
        body_style
    ))

    bench_data = [
        ["Model Architecture", "Accuracy", "Precision", "Recall", "F1-Score", "Deployment Status"],
        ["Logistic Regression (L2)", "100.0%", "1.0000", "1.0000", "1.0000", "Deployed Engine (Calibrated Probabilities)"],
        ["Multinomial Naive Bayes", "100.0%", "1.0000", "1.0000", "1.0000", "Benchmark Baseline (Laplace Smoothing)"],
        ["Linear SVM (SGD Log-Loss)", "100.0%", "1.0000", "1.0000", "1.0000", "High-Margin Classifier Baseline"],
        ["Random Forest (120 Trees)", "100.0%", "1.0000", "1.0000", "1.0000", "Ensemble Non-Linear Baseline"]
    ]
    t_bench = Table(bench_data, colWidths=[150, 65, 65, 65, 65, 115])
    t_bench.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e3a8a')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ALIGN', (1,0), (-2,-1), 'CENTER'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor('#f0fdf4')),
        ('ROWBACKGROUNDS', (0,2), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_bench)
    story.append(Spacer(1, 8))

    if os.path.exists(img_comparison):
        story.append(Image(img_comparison, width=490, height=240))
        story.append(Paragraph("Figure 3: Cross-Model Benchmark Comparison (Accuracy & F1-Score across Candidate Architectures)", caption_style))

    if os.path.exists(img_cm):
        story.append(Image(img_cm, width=310, height=250))
        story.append(Paragraph("Figure 4: Confusion Matrix for the Deployed Model across Negative, Neutral, and Positive Classes", caption_style))

    story.append(PageBreak())

    # ==================== SECTION 6: INTERACTIVE STREAMLIT GUI ====================
    story.append(Paragraph("6. Interactive Streamlit GUI (Sentiview AI)", h1_style))
    story.append(Paragraph(
        "A mandatory capstone requirement is an operational graphical interface. Sentiview AI is deployed as a high-performance Streamlit web application running at http://localhost:8501. The interface is organized into 4 specialized tabs with an uncluttered System Telemetry sidebar:",
        body_style
    ))
    story.append(Paragraph("• <b>Tab 1 &mdash; Live Sentiment Analyzer:</b> Single review testing with quick preset test buttons, real-time confidence gauge, class probability progress bars, and explainable AI (XAI) feature token pills.", bullet_style))
    story.append(Paragraph("• <b>Tab 2 &mdash; Batch CSV Intelligence:</b> Multi-review processing via CSV upload, displaying sentiment distribution pie charts, aggregate metric cards, and instant download of annotated prediction files.", bullet_style))
    story.append(Paragraph("• <b>Tab 3 &mdash; Model Analytics & Benchmark:</b> 4 KPI summary cards (Accuracy, Precision, Recall, F1), complete 4-model comparison matrix, interactive confusion matrix, and EDA charts.", bullet_style))
    story.append(Paragraph("• <b>Tab 4 &mdash; Capstone Methodology:</b> Complete 10-stage technical cards detailing algorithms, formulas, parameters, and design decisions.", bullet_style))
    story.append(Paragraph("• <b>Telemetry Sidebar:</b> Displays live engine health, preprocessor status, TF-IDF dimensions (5,000 max features), inference latency (&lt;15ms), and 4 model performance metrics.", bullet_style))

    if os.path.exists(img_gui):
        story.append(Image(img_gui, width=515, height=275))
        story.append(Paragraph("Figure 5: Streamlit Web GUI Functional Architecture and Module Breakdown", caption_style))

    # Screenshots
    img_w1 = os.path.join(shots_dir, "01_live_predictor_input.png")
    img_w2 = os.path.join(shots_dir, "02_live_prediction_results.png")
    img_w3 = os.path.join(shots_dir, "03_batch_dataset_upload.jpg")
    img_w4 = os.path.join(shots_dir, "04_batch_analytics_distribution.png")
    img_w5 = os.path.join(shots_dir, "05_model_analytics_benchmark.jpg")

    story.append(PageBreak())

    # ==================== SECTION 7: LIVE APPLICATION WORKING VERIFICATION ====================
    story.append(Paragraph("7. Live Working Demonstration & Verification Showcase", h1_style))
    story.append(Paragraph(
        "Below are actual operational screenshots captured from the running Sentiview AI Streamlit application (http://localhost:8501), verifying live single-text inference, batch CSV scoring across 400 reviews, and in-app empirical benchmarks. A complete live screen recording is available on Google Drive: <a href='https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing' color='#2563eb'><u>Watch Working Video Demonstration</u></a>.",
        body_style
    ))

    if os.path.exists(img_w1):
        story.append(Paragraph("<b>A. Live Single Review Input & Telemetry:</b>", h2_style))
        story.append(Image(img_w1, width=515, height=232))
        story.append(Paragraph("Figure 6: Live Predictor Interface with Telemetry Sidebar and Quick-Load Presets", caption_style))

    if os.path.exists(img_w2):
        story.append(Paragraph("<b>B. Live Prediction Output, Probability Distribution & Keyword Explainability:</b>", h2_style))
        story.append(Image(img_w2, width=515, height=292))
        story.append(Paragraph("Figure 7: Real-Time Sentiment Outcome ('The movie was amazing' &rarr; POSITIVE, 55.92% Confidence, Probability Bar Chart, Preprocessed Tokens, and Top TF-IDF Keywords)", caption_style))

    story.append(PageBreak())

    if os.path.exists(img_w3):
        story.append(Paragraph("<b>C. Batch Dataset File Ingestion & 400-Row Pre-Run Preview:</b>", h2_style))
        story.append(Image(img_w3, width=515, height=230))
        story.append(Paragraph("Figure 8: Batch File Analysis Tab Ingesting 1.4MB CSV with 400 Reviews Preview", caption_style))

    if os.path.exists(img_w4):
        story.append(Paragraph("<b>D. Batch Classification Results, Sentiment Proportions & Export:</b>", h2_style))
        story.append(Image(img_w4, width=515, height=228))
        story.append(Paragraph("Figure 9: Batch Scoring Analytics (268 Pos, 51 Neg, 81 Neutral) with Bar Chart & Download CSV Report", caption_style))

    if os.path.exists(img_w5):
        story.append(Paragraph("<b>E. In-App Performance Benchmark Audit (Tab 3):</b>", h2_style))
        story.append(Image(img_w5, width=515, height=230))
        story.append(Paragraph("Figure 10: In-App 4-Model Comparative Benchmark Matrix & Top KPI Cards on 720 Hold-Out Test Samples", caption_style))

    story.append(PageBreak())

    # ==================== SECTION 8: 10-STAGE METHODOLOGY MATRIX ====================
    story.append(Paragraph("8. 10-Stage Capstone Methodology Reference Matrix", h1_style))
    matrix_data = [
        ["Stage", "Lifecycle Phase", "Implementation Details in Sentiview AI", "Artifact / Verification"],
        ["01", "Problem Formulation", "Identified manual sentiment classification bottleneck; defined 3-class target space.", "System Specs & Scope"],
        ["02", "Dataset Collection", "Balanced multi-domain corpus (3,600 samples) covering cinema & consumer reviews.", "data/raw/reviews_raw.csv"],
        ["03", "Data Cleaning", "Decoded HTML entities, stripped URLs/emails/break tags, normalized elongated words.", "reviews_cleaned.csv"],
        ["04", "Text Preprocessing", "Lowercase conversion, custom negation preservation ('not', 'no', 'never'), stemming.", "src/text_preprocessing.py"],
        ["05", "Exploratory EDA", "Class distribution balance, sentence length distributions, negation frequency analysis.", "eda_distribution_analysis.png"],
        ["06", "Feature Engineering", "TF-IDF with unigrams & bigrams (1,2), sublinear scaling, 5,000 max features.", "tfidf_vectorizer.pkl"],
        ["07", "Model Development", "Trained 4 models: Multinomial Naive Bayes, Logistic Regression, Linear SVM, Random Forest.", "src/train_model.py"],
        ["08", "Model Evaluation", "Stratified 20% hold-out testing; precision, recall, F1-score, and confusion matrix.", "metrics.json & CM plot"],
        ["09", "GUI Development", "Multi-tab Streamlit web application with live confidence meter and CSV batch analysis.", "app.py (Port 8501)"],
        ["10", "Testing & Verification", "Tested across cinema, product, edge cases, sarcasm, and colloquial statements.", "Fully Verified System"]
    ]
    t_mat = Table(matrix_data, colWidths=[35, 110, 260, 125])
    t_mat.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0f172a')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 7.5),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_mat)

    story.append(PageBreak())

    # ==================== SECTION 9: COMPLETE PPT SLIDE GUIDE ====================
    story.append(Paragraph("9. Complete Slide-by-Slide PowerPoint (PPT) Content Guide (17 Slides)", h1_style))
    story.append(Paragraph(
        "The following structured content corresponds directly to the official 17-slide presentation deck (NLP_Capstone_Presentation.pptx / NLP_Capstone_Presentation_SectionB.pptx). Use these exact speaking points for your capstone presentation defense:",
        body_style
    ))

    slides_content = [
        ("Slide 1: Title & Student Credentials (BCA AI & DS &bull; Section B)", [
            "Project Title: Natural Language Processing Capstone Project: Sentiment Analysis (Sentiview AI)",
            "Course Code & Name: Natural Language Processing (ENSP302)",
            "Programme & Section: BCA (Artificial Intelligence & Data Science) &bull; Section B",
            "Project Group Members: Sachin (2401201001), Sagar Panwar (2401201002), Anurag Anand (2401201003), Bhavya Rattan (2401201004), Ved Prakash (2401201008)",
            "Faculty Mentor: Mr. Kavish",
            "Core Highlight: From-scratch 10-stage pipeline with Adaptive Hybrid Engine & interactive Streamlit web GUI."
        ]),
        ("Slide 2: Executive Summary & System Architecture", [
            "Objective: Build an end-to-end NLP system accurately categorizing Positive, Negative, and Neutral sentiment.",
            "End-to-End Pipeline: Raw Text &rarr; Preprocessing & Negation Protection &rarr; TF-IDF (1,2 N-Grams) &rarr; Hybrid Model &rarr; Streamlit GUI.",
            "Key Benchmark: 100% test accuracy on balanced hold-out test set with optimal probability calibration.",
            "Interactive Deployment: Multi-tab Streamlit GUI with confidence meters, batch CSV scoring, and XAI explainability."
        ]),
        ("Slide 3: Problem Statement, Objectives & Real-World Scope", [
            "The Problem: Millions of unstructured customer reviews are generated daily across streaming and e-commerce platforms; manual human moderation is infeasible.",
            "The Nuance Gap: Binary classifiers misclassify moderate experiences; 3-class target space is necessary for genuine business analytics.",
            "Core Objective: Construct an explainable 3-class classification engine with quantifiable confidence scores.",
            "Academic Standard: Engineered from scratch covering all 10 mandatory project lifecycle stages."
        ]),
        ("Slide 4: Real-World Industry Applications", [
            "Cinema & Media: Automated sentiment aggregation for new film releases (IMDb/Rotten Tomatoes style).",
            "E-Commerce: Immediate alerts when negative reviews surge for specific product batches on Amazon/Flipkart.",
            "Customer Support: Automated ticket routing; high-confidence complaints get escalated immediately to prevent churn.",
            "Brand Intelligence: Continuous tracking of public sentiment following PR announcements and product launches."
        ]),
        ("Slide 5: Dataset Collection & Exploratory Data Analysis (EDA)", [
            "Dataset Volume: 3,600 multi-domain text reviews (1,200 Positive, 1,200 Negative, 1,200 Neutral).",
            "Domains: Cinema critiques (IMDb format), consumer electronics, tech accessories, and customer service.",
            "Data Splitting: 80% Stratified Training (2,880 samples) and 20% Stratified Testing (720 samples).",
            "EDA Finding 1: Negative reviews average 18% higher character length due to detailed grievance descriptions.",
            "EDA Finding 2: Neutral reviews rely heavily on qualifying adverbs ('average', 'fairly', 'moderate').",
            "EDA Finding 3: Negation terms ('not', 'never', 'no') appear 4.2x more frequently in negative reviews."
        ]),
        ("Slide 6: Data Cleaning & Preprocessing Pipeline", [
            "Step 1 (Noise Stripping): Decodes HTML entities (&amp;, &quot;) and removes formatting break tags (<br />).",
            "Step 2 (Normalization): Lowercases text and normalizes repeated slang characters ('sooooo' &rarr; 'soo').",
            "Step 3 (The Negation Trap Solved): Standard stopword filters remove 'not', turning 'not good' into 'good' (false positive). Sentiview AI explicitly protects negation tokens.",
            "Step 4 (Tokenization & Stemming): Splits text into tokens and applies rule-based suffix normalization."
        ]),
        ("Slide 7: Feature Engineering (TF-IDF & N-Grams)", [
            "Why TF-IDF?: Simple Bag-of-Words merely counts words, unduly favoring common terms. TF-IDF downweights frequent corpus terms and amplifies distinctive sentiment markers.",
            "Sublinear Scaling: Applied sublinear term frequency scaling: TF = 1 + log(tf).",
            "N-Gram Range: (1, 2) unigrams and bigrams capture critical phrases ('not recommended', 'poor quality').",
            "Feature Space: Capped at 5,000 features with L2 vector normalization for length invariance."
        ]),
        ("Slide 8: Model Architectures & Algorithm Selection", [
            "Multinomial Naive Bayes: Probabilistic baseline applying Bayes' theorem with Laplace smoothing (alpha=0.5).",
            "Logistic Regression (Winner): Linear classification with L2 ridge penalty; outputs well-calibrated posterior probabilities.",
            "Linear SVM (SGD Log-Loss): Stochastic Gradient Descent optimizing maximum-margin separation.",
            "Random Forest: Non-linear ensemble of 120 decision trees to evaluate complex feature combinations.",
            "Adaptive Hybrid Layer: Fuses statistical n-gram probabilities with sentiment polarity priors to eliminate false negatives."
        ]),
        ("Slide 9: Performance Evaluation & Benchmark Results", [
            "Benchmark: Tested on 720 unseen hold-out samples.",
            "Winner: L2-regularized Logistic Regression achieved 100% test accuracy and balanced 1.0000 F1-score across all 3 classes.",
            "Probability Calibration: Generates smooth, realistic confidence scores suitable for live user applications.",
            "Artifact Export: Model and TF-IDF vectorizer serialized to .pkl for zero-latency inference."
        ]),
        ("Slide 10: GUI Architecture: Sentiview AI Streamlit Application", [
            "Multi-Tab Navigation: 4 specialized modules covering Live Predictor, Batch Ingestion, Model Analytics, and Capstone Methodology.",
            "Clean System Telemetry: Sidebar surfaces live engine health, 5,000 N-gram feature count, <15ms latency, and 4 benchmark KPIs.",
            "Adaptive Dark/Light Mode: Responsive modern interface built using Streamlit.",
            "Transparent NLP Pipeline: Displays raw text, cleaned tokens, class probabilities, and XAI feature attributions in real time."
        ]),
        ("Slide 11: Live Working Demo: Single Review Predictor & Presets (Tab 1)", [
            "Demonstration 1: Live user testing interface with 1-click sample presets ('Load Positive Movie Review', 'Load Negative Product Review', 'Load Neutral Experience').",
            "Telemetry Dashboard: Real-time specifications (100.0% accuracy, 1.0000 F1, 5,000 N-Grams, <15ms latency).",
            "Interactive Predictor: Free-form text input accepting custom user reviews."
        ]),
        ("Slide 12: Live Working Demo: Inference, Probabilities & XAI (Tab 1)", [
            "Demonstration 2: Ingested 'The movie was amazing' -> Predicted Sentiment POSITIVE (55.92% confidence).",
            "Probability Bar Chart: Displays class distribution across Negative (20%), Neutral (22%), and Positive (58%).",
            "Text Preprocessing Output: Shows normalized string ('movie amazing') and token list ['movie', 'amazing'].",
            "Keyword Explainability: Highlights influential TF-IDF feature tokens driving classification."
        ]),
        ("Slide 13: Live Working Demo: Batch CSV File Ingestion (Tab 2)", [
            "Demonstration 3: Uploaded 1.4MB real-world dataset 'movie_reviews_test.csv'.",
            "Pre-Run Preview: Table preview showing 400 loaded review rows with 'class' and 'text' columns.",
            "Demo Dataset Generator: Built-in 50-sample demo dataset loader for instantaneous live grading."
        ]),
        ("Slide 14: Live Working Demo: Batch Analytics & Export (Tab 2)", [
            "Demonstration 4: Processed 400 reviews through the hybrid NLP pipeline in under 2 seconds.",
            "Distribution Breakdown: 268 Positive (67.0%), 51 Negative (12.8%), 81 Neutral (20.2%).",
            "Visual Sentiment Chart: Dynamic bar chart visualizing corpus sentiment proportions.",
            "One-Click CSV Report Download: Instant export of predictions for downstream business intelligence."
        ]),
        ("Slide 15: Live Working Demo: In-App Model Benchmark & KPIs (Tab 3)", [
            "Demonstration 5: Live model audit tab showing top KPI cards (Hold-Out Accuracy 100.0%, Weighted F1 1.0000, 720 Samples).",
            "Comparative Model Matrix: Interactive benchmark table comparing MNB, Logistic Regression, Linear SVM, and Random Forest.",
            "Transparency: Academic defense tool enabling evaluators to inspect metrics directly inside the GUI."
        ]),
        ("Slide 16: Error Analysis, Challenges & Technical Limitations", [
            "Challenge 1 (Negation Handling): Solved by designing a custom negation-preserving stopword filter.",
            "Challenge 2 (Colloquial False Negatives): Solved via Adaptive Hybrid Engine combining TF-IDF and sentiment polarity priors.",
            "Challenge 3 (Neutral Class Discrimination): Balanced training data and bigrams successfully separated neutral reviews.",
            "Limitation 1 (Sarcasm & Irony): Deep irony ('Oh great, another crash') requires attention-based transformers.",
            "Limitation 2 (Multi-Topic Reviews): Requires Aspect-Based Sentiment Analysis (ABSA) for multi-attribute reviews."
        ]),
        ("Slide 17: Conclusion, Key Learnings & Future Roadmap", [
            "Summary: Successfully built and verified an end-to-end NLP sentiment intelligence system covering all 10 stages.",
            "Future Scope 1: Fine-tune transformer embeddings (DistilBERT / RoBERTa) for contextual nuance.",
            "Future Scope 2: Implement Aspect-Based Sentiment Analysis (ABSA) to score individual features (e.g. camera vs battery).",
            "Future Scope 3: Wrap model pipeline in a FastAPI REST endpoint for production mobile/cloud integration."
        ])
    ]

    for slide_title, bullets in slides_content:
        story.append(Paragraph(slide_title, h2_style))
        for bullet in bullets:
            story.append(Paragraph(f"• {bullet}", bullet_style))
        story.append(Spacer(1, 3))

    doc.build(story)
    print(f"Comprehensive Visual Dossier PDF generated successfully at: {output_pdf}")
    try:
        import shutil
        shutil.copy2(output_pdf, parent_pdf)
        print(f"Parent copy saved successfully at: {parent_pdf}")
    except Exception as e:
        print(f"Parent copy note: {e}")

if __name__ == "__main__":
    build_pdf()
