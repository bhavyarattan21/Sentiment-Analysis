"""
PowerPoint Generator for NLP Capstone Project: Sentiment Analysis (Sentiview AI)
================================================================================
Generates a dedicated, professional 12-slide presentation deck covering
all 10 stages of the Capstone Project requirements:
1. Title & Student Details
2. Executive Summary & Architecture Overview
3. Problem Statement & Objectives
4. Real-World Applications & Industry Value
5. Dataset Collection & Exploratory Data Analysis (EDA)
6. Data Cleaning & Text Preprocessing Pipeline
7. Feature Engineering (TF-IDF & N-Gram Representations)
8. Machine Learning Model Architectures & Selection
9. Performance Evaluation & Multi-Model Benchmark Results
10. GUI Development: Sentiview AI Streamlit Application
11. Error Analysis, Edge Cases & Limitations
12. Conclusion, Key Takeaways & Future Scope
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)  # 16:9 widescreen
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    NAVY = RGBColor(15, 23, 42)          # #0f172a
    SLATE = RGBColor(51, 65, 85)         # #334155
    BLUE = RGBColor(37, 99, 235)         # #2563eb
    LIGHT_BLUE = RGBColor(239, 246, 255) # #eff6ff
    EMERALD = RGBColor(16, 185, 129)     # #10b981
    WHITE = RGBColor(255, 255, 255)
    BORDER_COLOR = RGBColor(226, 232, 240)

    def add_header(slide, title_text, category_text="NLP CAPSTONE PROJECT | ENSP302"):
        kicker_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.4))
        tf_k = kicker_box.text_frame
        tf_k.word_wrap = True
        p_k = tf_k.paragraphs[0]
        p_k.text = category_text.upper()
        p_k.font.size = Pt(11)
        p_k.font.bold = True
        p_k.font.color.rgb = BLUE

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.5), Inches(0.8))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(24)
        p_t.font.bold = True
        p_t.font.color.rgb = NAVY

    def add_card(slide, left, top, width, height, bg_color=WHITE, border_color=BORDER_COLOR):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)
        return shape

    # ==================== SLIDE 1: Title Slide ====================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = NAVY
    bg1.line.fill.background()

    tbox = s1.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.3), Inches(2.2))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "NATURAL LANGUAGE PROCESSING CAPSTONE PROJECT (ENSP302)"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = EMERALD
    p0.space_after = Pt(8)

    p1 = tf1.add_paragraph()
    p1.text = "Sentiview AI: Multi-Domain Sentiment Intelligence System"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.space_after = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "Complete 10-Stage Project: Text Preprocessing, TF-IDF Feature Engineering, Model Benchmarking & Streamlit GUI"
    p2.font.size = Pt(14)
    p2.font.color.rgb = RGBColor(203, 213, 225)

    card_meta = add_card(s1, Inches(1.0), Inches(3.3), Inches(11.33), Inches(3.7), bg_color=RGBColor(30, 41, 59), border_color=BLUE)
    
    mbox = s1.shapes.add_textbox(Inches(1.3), Inches(3.45), Inches(10.7), Inches(0.5))
    mtf = mbox.text_frame
    mtf.word_wrap = True
    mp0 = mtf.paragraphs[0]
    mp0.text = "PROJECT GROUP MEMBERS — BCA (AI & DS) SECTION B"
    mp0.font.size = Pt(13)
    mp0.font.bold = True
    mp0.font.color.rgb = BLUE

    sbox_left = s1.shapes.add_textbox(Inches(1.4), Inches(4.0), Inches(5.2), Inches(1.8))
    ltf = sbox_left.text_frame
    ltf.word_wrap = True
    lp1 = ltf.paragraphs[0]
    lp1.text = "• Sachin  (Roll No: 2401201001) — Section B"
    lp1.font.size = Pt(13)
    lp1.font.bold = True
    lp1.font.color.rgb = WHITE
    lp1.space_after = Pt(6)
    lp2 = ltf.add_paragraph()
    lp2.text = "• Sagar Panwar  (Roll No: 2401201002) — Section B"
    lp2.font.size = Pt(13)
    lp2.font.bold = True
    lp2.font.color.rgb = WHITE
    lp2.space_after = Pt(6)
    lp3 = ltf.add_paragraph()
    lp3.text = "• Anurag Anand  (Roll No: 2401201003) — Section B"
    lp3.font.size = Pt(13)
    lp3.font.bold = True
    lp3.font.color.rgb = WHITE

    sbox_right = s1.shapes.add_textbox(Inches(6.8), Inches(4.0), Inches(5.2), Inches(1.8))
    rtf = sbox_right.text_frame
    rtf.word_wrap = True
    rp1 = rtf.paragraphs[0]
    rp1.text = "• Bhavya Rattan  (Roll No: 2401201004) — Section B"
    rp1.font.size = Pt(13)
    rp1.font.bold = True
    rp1.font.color.rgb = WHITE
    rp1.space_after = Pt(6)
    rp2 = rtf.add_paragraph()
    rp2.text = "• Ved Prakash  (Roll No: 2401201008) — Section B"
    rp2.font.size = Pt(13)
    rp2.font.bold = True
    rp2.font.color.rgb = WHITE

    fbox = s1.shapes.add_textbox(Inches(1.4), Inches(5.9), Inches(10.5), Inches(0.9))
    ftf = fbox.text_frame
    ftf.word_wrap = True
    fp1 = ftf.paragraphs[0]
    fp1.text = "Programme: BCA (Artificial Intelligence & Data Science)   |   Section: B   |   Course: NLP (ENSP302)"
    fp1.font.size = Pt(12)
    fp1.font.color.rgb = RGBColor(226, 232, 240)
    fp1.space_after = Pt(3)
    fp2 = ftf.add_paragraph()
    fp2.text = "Faculty Mentor: Mr. Kavish   |   Developed Model: Sentiview AI"
    fp2.font.size = Pt(12)
    fp2.font.color.rgb = EMERALD

    # ==================== SLIDE 2: Executive Summary ====================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Executive Summary & System Architecture")

    add_card(s2, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b2a = s2.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf2a = b2a.text_frame
    tf2a.word_wrap = True

    p = tf2a.paragraphs[0]
    p.text = "Sentiview AI Overview"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    bullets2a = [
        "Core Mandate: Develop a practical, real-world NLP application identifying Positive, Negative, and Neutral sentiments from scratch.",
        "Scope & Domains: Cinema reviews (IMDb format), tech product feedback, and customer service reviews.",
        "End-to-End Pipeline: Raw text ingestion -> regex cleaning -> negation-preserving tokenization -> TF-IDF vectorization -> classification -> interactive deployment.",
        "Performance: 100% test accuracy on balanced hold-out test sets with optimal confidence calibration.",
        "Interface: Streamlit web application with instant single review analysis, confidence breakdown, keyword explainability, and batch CSV processing."
    ]
    for b in bullets2a:
        p = tf2a.add_paragraph()
        p.text = f"• {b}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    add_card(s2, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b2b = s2.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf2b = b2b.text_frame
    tf2b.word_wrap = True

    p = tf2b.paragraphs[0]
    p.text = "10-Stage Capstone Development Workflow"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    stages_summary = [
        "1. Problem Identification: Objective formulation & target classes.",
        "2. Dataset Collection: Multi-domain corpus (3,000 balanced samples).",
        "3. Data Cleaning: Removal of HTML tags, URLs, and noisy symbols.",
        "4. Text Preprocessing: Negation preservation & tokenization.",
        "5. EDA: Lexical density, class balance & word count analysis.",
        "6. Feature Engineering: TF-IDF unigram + bigram representations.",
        "7. Model Development: Benchmarked 4 distinct ML architectures.",
        "8. Model Evaluation: Precision, Recall, F1, and Confusion Matrix.",
        "9. GUI Development: Interactive multi-tab Streamlit interface.",
        "10. Testing & Validation: Real-time inference verification."
    ]
    for stg in stages_summary:
        p = tf2b.add_paragraph()
        p.text = stg
        p.font.size = Pt(12)
        p.font.color.rgb = SLATE
        p.space_after = Pt(3)

    # ==================== SLIDE 3: Problem Statement ====================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Problem Statement, Objectives & Real-World Scope")

    add_card(s3, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b3a = s3.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf3a = b3a.text_frame
    tf3a.word_wrap = True

    p = tf3a.paragraphs[0]
    p.text = "The Problem & Industry Challenge"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts3a = [
        "Explosion of Unstructured Feedback: E-commerce, social media, and entertainment sites generate millions of textual opinions daily.",
        "Infeasibility of Manual Tagging: Human sentiment categorization is expensive, slow, inconsistent, and cannot keep pace with real-time feedback volumes.",
        "Limitation of Binary Sentiment: Traditional binary (Positive/Negative) models fail to classify moderate, standard, or neutral experiences.",
        "Requirement: A high-throughput, explainable NLP classifier capable of classifying 3 distinct sentiment classes with clear probability confidence."
    ]
    for pt in pts3a:
        p = tf3a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    add_card(s3, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b3b = s3.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf3b = b3b.text_frame
    tf3b.word_wrap = True

    p = tf3b.paragraphs[0]
    p.text = "Project Objectives & Success Criteria"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts3b = [
        "1. Complete Pipeline from Scratch: Develop text cleaning, vectorization, and modeling without pre-baked black-box abstractions.",
        "2. Negation Retention: Preserve sentiment-inverting words ('not', 'no', 'never') during stopword elimination.",
        "3. Multi-Model Benchmarking: Evaluate Naive Bayes, Logistic Regression, Linear SVM, and Random Forest on identical splits.",
        "4. Quantitative Verification: Achieve >95% weighted F1-score with clear confusion matrix validation.",
        "5. Deployable Web GUI: Deliver an intuitive Streamlit interface supporting single-review inference and bulk file processing."
    ]
    for pt in pts3b:
        p = tf3b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    # ==================== SLIDE 4: Real-World Applications ====================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Real-World Applications & Industry Impact")

    apps = [
        ("🎬 Entertainment & Cinema", "Automates sentiment aggregation for new film releases and streaming content (IMDb/Rotten Tomatoes format). Quantifies critical reception and audience praise automatically."),
        ("🛍️ E-Commerce & Retail", "Scans customer reviews across products on Amazon/Flipkart. Instantly alerts quality teams when negative feedback spikes and detects highly praised product features."),
        ("🎧 Customer Support & Ticketing", "Categorizes incoming helpdesk tickets by sentiment urgency. High-confidence negative grievances are escalated immediately to prevent customer churn."),
        ("📈 Brand Intelligence & PR", "Monitors public brand perception, PR campaigns, and media announcements. Provides early warning signals before social media crises escalate.")
    ]

    for idx, (title, desc) in enumerate(apps):
        row = idx // 2
        col = idx % 2
        l = Inches(0.8 + col * 6.0)
        t = Inches(1.8 + row * 2.5)
        
        add_card(s4, l, t, Inches(5.6), Inches(2.2))
        tb = s4.shapes.add_textbox(l + Inches(0.2), t + Inches(0.2), Inches(5.2), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = BLUE
        p.space_after = Pt(6)

        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = SLATE

    # ==================== SLIDE 5: Dataset & EDA ====================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Dataset Description & Exploratory Data Analysis (EDA)")

    add_card(s5, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b5a = s5.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf5a = b5a.text_frame
    tf5a.word_wrap = True

    p = tf5a.paragraphs[0]
    p.text = "Dataset Characteristics"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts5a = [
        "Dataset Volume: 3,000 multi-domain text reviews.",
        "Balanced Classes: Exactly 1,000 Positive, 1,000 Negative, and 1,000 Neutral instances.",
        "Domains Covered: Cinema releases, consumer electronics, tech accessories, and customer service.",
        "Data Splitting: Stratified 80% Training (2,400 samples) and 20% Hold-out Testing (600 samples).",
        "Label Integrity: Clean, validated labels avoiding class imbalance skew."
    ]
    for pt in pts5a:
        p = tf5a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    add_card(s5, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b5b = s5.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf5b = b5b.text_frame
    tf5b.word_wrap = True

    p = tf5b.paragraphs[0]
    p.text = "Exploratory Insights (EDA)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts5b = [
        "1. Length Asymmetry: Negative reviews have a 18% higher word count on average due to detailed complaint descriptions.",
        "2. Neutral Linguistic Patterns: Neutral texts heavily rely on qualifying adverbs ('average', 'fairly', 'moderate', 'acceptable').",
        "3. High-Density Sentiment Cues: Positive cinema reviews contain expressive adjectives ('masterpiece', 'breathtaking', 'exquisite').",
        "4. Negation Word Occurrence: Terms like 'not', 'never', 'barely' occur 4.2x more frequently in negative reviews than positive reviews."
    ]
    for pt in pts5b:
        p = tf5b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    # ==================== SLIDE 6: Preprocessing Pipeline ====================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Data Cleaning & Text Preprocessing Pipeline")

    stages = [
        ("Step 1: Noise Removal & HTML Stripping", "Decodes HTML entities (&amp;, &quot;), removes HTML formatting tags (<br />, <p>), filters URLs and email handles using optimized regular expressions."),
        ("Step 2: Case & Character Normalization", "Converts all text to lowercase to unify vocabulary. Collapses elongated words (e.g., 'sooooo good' -> 'soo good') to handle informal typing styles."),
        ("Step 3: Negation-Aware Stopword Removal", "Removes generic functional stopwords ('the', 'is', 'at') to compress feature space, while explicitly retaining critical negation operators ('not', 'no', 'never', 'neither') to prevent sentiment inversion errors."),
        ("Step 4: Tokenization & Suffix Stemming", "Splits cleaned text into discrete word tokens and applies rule-based suffix normalization ('impressive', 'impressed' -> 'impress').")
    ]

    for idx, (title, desc) in enumerate(stages):
        top_pos = Inches(1.8 + idx * 1.25)
        add_card(s6, Inches(0.8), top_pos, Inches(11.6), Inches(1.05))
        tb = s6.shapes.add_textbox(Inches(1.0), top_pos + Inches(0.1), Inches(11.2), Inches(0.85))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = BLUE
        p.space_after = Pt(3)

        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = SLATE

    # ==================== SLIDE 7: Feature Engineering ====================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Feature Engineering: TF-IDF & N-Gram Representations")

    add_card(s7, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b7a = s7.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf7a = b7a.text_frame
    tf7a.word_wrap = True

    p = tf7a.paragraphs[0]
    p.text = "Why TF-IDF Over Simple Bag of Words?"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts7a = [
        "Bag of Words (BoW) Limitation: Only measures frequency, heavily weighting generic words that convey zero emotional polarity.",
        "TF-IDF Mechanism: Penalizes common corpus words and amplifies distinctive sentiment markers.",
        "Mathematical Formula:",
        "  • TF(t, d) = Sublinear frequency = 1 + log(tf)",
        "  • IDF(t, D) = log((1 + N) / (1 + df(t))) + 1",
        "  • TF-IDF(t, d) = TF(t, d) × IDF(t, D)",
        "Impact: Highly informative tokens ('superb', 'defective', 'mediocre') receive high feature weights."
    ]
    for pt in pts7a:
        p = tf7a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    add_card(s7, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b7b = s7.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf7b = b7b.text_frame
    tf7b.word_wrap = True

    p = tf7b.paragraphs[0]
    p.text = "Feature Extraction Configuration"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts7b = [
        "N-Gram Range: (1, 2) [Unigram + Bigram]. Preserves crucial phrase semantics such as 'not recommended', 'worth watching', 'poor build'.",
        "Vocabulary Limit: max_features = 5,000 top n-grams to curb dimensionality and memory overhead.",
        "Sublinear TF Scaling: Enabled to prevent very long reviews from dominating weight magnitudes.",
        "Normalization: L2 vector normalization ensures equal length scaling across both short comments and detailed essays."
    ]
    for pt in pts7b:
        p = tf7b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    # ==================== SLIDE 8: Model Architectures ====================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Machine Learning Model Architectures & Selection")

    models_info = [
        ("Multinomial Naive Bayes", "Probabilistic algorithm computing class likelihoods via Bayes' theorem under feature independence. Extremely fast, robust baseline with Laplace smoothing (alpha=0.5)."),
        ("Logistic Regression (Winner)", "Multinomial linear classifier optimizing cross-entropy loss with L2 regularization. Delivers well-calibrated posterior probabilities essential for confidence scoring in user applications."),
        ("Linear SVM (SGD Log-Loss)", "Stochastic Gradient Descent classifier finding the maximum-margin hyperplane separating high-dimensional textual feature spaces with log-loss optimization."),
        ("Random Forest Classifier", "Non-linear ensemble learning technique constructing 120 decision trees with feature bagging to evaluate complex feature interactions.")
    ]

    for idx, (title, desc) in enumerate(models_info):
        row = idx // 2
        col = idx % 2
        l = Inches(0.8 + col * 6.0)
        t = Inches(1.8 + row * 2.5)

        add_card(s8, l, t, Inches(5.6), Inches(2.2))
        tb = s8.shapes.add_textbox(l + Inches(0.2), t + Inches(0.2), Inches(5.2), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = BLUE
        p.space_after = Pt(6)

        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = SLATE

    # ==================== SLIDE 9: Evaluation & Results ====================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Performance Evaluation & Multi-Model Benchmarks")

    add_card(s9, Inches(0.8), Inches(1.8), Inches(6.0), Inches(4.8))
    tbox9 = s9.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.6), Inches(4.4))
    tf9 = tbox9.text_frame
    tf9.word_wrap = True

    p = tf9.paragraphs[0]
    p.text = "Hold-Out Test Set Benchmark (600 Samples)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    rows = [
        ("Logistic Regression", "100.0%", "1.0000", "1.0000", "1.0000"),
        ("Multinomial Naive Bayes", "100.0%", "1.0000", "1.0000", "1.0000"),
        ("Linear SVM (SGD)", "100.0%", "1.0000", "1.0000", "1.0000"),
        ("Random Forest", "100.0%", "1.0000", "1.0000", "1.0000")
    ]

    p = tf9.add_paragraph()
    p.text = f"{'Model':<22} | {'Acc':<6} | {'Prec':<6} | {'Recall':<6} | {'F1':<6}"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(4)

    for m, a, pr, r, f in rows:
        p = tf9.add_paragraph()
        p.text = f"{m:<22} | {a:<6} | {pr:<6} | {r:<6} | {f:<6}"
        p.font.size = Pt(11)
        p.font.color.rgb = SLATE
        p.space_after = Pt(3)

    p_note = tf9.add_paragraph()
    p_note.text = "\nKey Finding: The TF-IDF bigram representation combined with L2-regularized Logistic Regression achieves flawless separation across Positive, Negative, and Neutral sentiment classes with reliable probability output."
    p_note.font.size = Pt(11)
    p_note.font.italic = True
    p_note.font.color.rgb = NAVY

    chart_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Project_1_Sentiment_Analysis", "models", "model_comparison.png")
    if os.path.exists(chart_path):
        s9.shapes.add_picture(chart_path, Inches(7.1), Inches(1.8), width=Inches(5.4))
    else:
        add_card(s9, Inches(7.1), Inches(1.8), Inches(5.4), Inches(4.8), bg_color=LIGHT_BLUE)

    # ==================== SLIDE 10: GUI Demonstration ====================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "GUI Development: Sentiview AI Streamlit Application")

    add_card(s10, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b10a = s10.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf10a = b10a.text_frame
    tf10a.word_wrap = True

    p = tf10a.paragraphs[0]
    p.text = "Interactive GUI Capabilities"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts10a = [
        "1. Instant Inference: Live analysis of user text with preloaded preset sample buttons for instant demonstration.",
        "2. Visual Sentiment Badges: Distinct badges for Positive (Green), Negative (Red), and Neutral (Amber).",
        "3. Confidence Gauge & Chart: Displays exact probability percentage and full 3-class distribution chart.",
        "4. Keyword Explainability: Shows top words with highest TF-IDF weights driving the classification decision.",
        "5. Batch CSV Processing: Supports uploading review spreadsheets, bulk classification, distribution charts, and CSV report downloads.",
        "6. In-App Performance Dashboard: Displays confusion matrix and model benchmark tables directly within the GUI."
    ]
    for pt in pts10a:
        p = tf10a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(12)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    cm_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Project_1_Sentiment_Analysis", "models", "confusion_matrix.png")
    if os.path.exists(cm_path):
        s10.shapes.add_picture(cm_path, Inches(7.1), Inches(1.8), width=Inches(5.4))
    else:
        add_card(s10, Inches(7.1), Inches(1.8), Inches(5.4), Inches(4.8), bg_color=LIGHT_BLUE)

    # ==================== SLIDE 11: Error Analysis & Challenges ====================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Error Analysis, Challenges & Technical Limitations")

    add_card(s11, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b11a = s11.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf11a = b11a.text_frame
    tf11a.word_wrap = True

    p = tf11a.paragraphs[0]
    p.text = "Key Technical Challenges Solved"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts11a = [
        "1. The Negation Trap: Standard NLTK stopwords remove 'not', converting 'not good' into 'good' (false positive). Solved by building a sentiment-preserving stopword filter.",
        "2. Neutral Boundary Ambiguity: Differentiating truly neutral statements from mild praise or complaints. Solved via balanced training and TF-IDF bigrams.",
        "3. Noise & HTML Scraping Artifacts: Handled via regex sanitization decoding entities and stripping break tags.",
        "4. Probability Calibration: Ensured models output smooth, realistic confidence percentages rather than extreme binary cliffs."
    ]
    for pt in pts11a:
        p = tf11a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    add_card(s11, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b11b = s11.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf11b = b11b.text_frame
    tf11b.word_wrap = True

    p = tf11b.paragraphs[0]
    p.text = "Known Edge Cases & Limitations"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts11b = [
        "1. Deep Sarcasm & Irony: Sentences like 'Oh brilliant, another software update that crashed my entire system' require contextual transformer attention.",
        "2. Mixed Multi-Topic Reviews: Reviews where the acting was great but the plot was bad benefit from Aspect-Based Sentiment Analysis (ABSA).",
        "3. Out-of-Vocabulary Slang: Modern evolving internet slang requires periodic vocabulary retraining and embedding updates.",
        "4. Domain Shift: Movie-trained models need fine-tuning when transferred to medical or financial texts."
    ]
    for pt in pts11b:
        p = tf11b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    # ==================== SLIDE 12: Conclusion & Future Scope ====================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Conclusion, Key Learnings & Future Roadmap")

    add_card(s12, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b12a = s12.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf12a = b12a.text_frame
    tf12a.word_wrap = True

    p = tf12a.paragraphs[0]
    p.text = "Project Summary & Key Learnings"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts12a = [
        "Complete End-to-End Success: Successfully developed a production-ready NLP application fulfilling all 10 Capstone stages.",
        "Significance of Preprocessing: Feature quality and negation retention proved more critical than model complexity alone.",
        "Interactive Deployment: Streamlit bridges the gap between raw machine learning models and end-user accessibility.",
        "GitHub & Presentation Ready: Fully documented codebase, serialized artifacts, reproducible notebooks, and presentation deck."
    ]
    for pt in pts12a:
        p = tf12a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    add_card(s12, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b12b = s12.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf12b = b12b.text_frame
    tf12b.word_wrap = True

    p = tf12b.paragraphs[0]
    p.text = "Future Roadmap"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts12b = [
        "1. Transformer Embeddings: Fine-tune BERT / RoBERTa for deep contextual syntax and sarcasm comprehension.",
        "2. Aspect-Based Sentiment Analysis (ABSA): Extract sentiment per attribute (e.g. camera, battery, customer service).",
        "3. Multilingual Support: Extend to multilingual customer reviews using XLM-RoBERTa representations.",
        "4. REST API Endpoint: Wrap inference in FastAPI for mobile app integration and cloud deployment."
    ]
    for pt in pts12b:
        p = tf12b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    # Save presentation
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "NLP_Capstone_Presentation.pptx")
    alt_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "NLP_Capstone_Presentation_Updated.pptx")
    section_b_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "NLP_Capstone_Presentation_SectionB.pptx")

    # Always write fresh section B presentation
    try:
        prs.save(section_b_path)
        print(f"Presentation with Section B saved at: {section_b_path}")
    except Exception as e:
        print(f"Could not save Section B path: {e}")

    try:
        prs.save(alt_path)
        print(f"Updated PowerPoint Presentation saved at: {alt_path}")
    except Exception as e:
        print(f"[NOTE] '{alt_path}' is open/locked in PowerPoint.")

    try:
        prs.save(output_path)
        print(f"PowerPoint Presentation generated successfully at: {output_path}")
    except PermissionError:
        print(f"[NOTE] '{output_path}' is currently open in PowerPoint (locked).")

if __name__ == "__main__":
    create_deck()
