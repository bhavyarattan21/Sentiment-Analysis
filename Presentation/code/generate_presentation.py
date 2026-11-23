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

    card_meta = add_card(s1, Inches(1.0), Inches(3.2), Inches(11.33), Inches(4.0), bg_color=RGBColor(30, 41, 59), border_color=BLUE)
    
    mbox = s1.shapes.add_textbox(Inches(1.3), Inches(3.35), Inches(10.7), Inches(0.4))
    mtf = mbox.text_frame
    mtf.word_wrap = True
    mp0 = mtf.paragraphs[0]
    mp0.text = "PROJECT GROUP MEMBERS — BCA (AI & DS) SECTION B"
    mp0.font.size = Pt(13)
    mp0.font.bold = True
    mp0.font.color.rgb = BLUE

    sbox_left = s1.shapes.add_textbox(Inches(1.4), Inches(3.8), Inches(5.2), Inches(1.5))
    ltf = sbox_left.text_frame
    ltf.word_wrap = True
    lp1 = ltf.paragraphs[0]
    lp1.text = "• Sachin  (Roll No: 2401201001) — Section B"
    lp1.font.size = Pt(13)
    lp1.font.bold = True
    lp1.font.color.rgb = WHITE
    lp1.space_after = Pt(5)
    lp2 = ltf.add_paragraph()
    lp2.text = "• Sagar Panwar  (Roll No: 2401201002) — Section B"
    lp2.font.size = Pt(13)
    lp2.font.bold = True
    lp2.font.color.rgb = WHITE
    lp2.space_after = Pt(5)
    lp3 = ltf.add_paragraph()
    lp3.text = "• Anurag Anand  (Roll No: 2401201003) — Section B"
    lp3.font.size = Pt(13)
    lp3.font.bold = True
    lp3.font.color.rgb = WHITE

    sbox_right = s1.shapes.add_textbox(Inches(6.8), Inches(3.8), Inches(5.2), Inches(1.5))
    rtf = sbox_right.text_frame
    rtf.word_wrap = True
    rp1 = rtf.paragraphs[0]
    rp1.text = "• Bhavya Rattan  (Roll No: 2401201004) — Section B"
    rp1.font.size = Pt(13)
    rp1.font.bold = True
    rp1.font.color.rgb = WHITE
    rp1.space_after = Pt(5)
    rp2 = rtf.add_paragraph()
    rp2.text = "• Ved Prakash  (Roll No: 2401201008) — Section B"
    rp2.font.size = Pt(13)
    rp2.font.bold = True
    rp2.font.color.rgb = WHITE

    fbox = s1.shapes.add_textbox(Inches(1.4), Inches(5.4), Inches(10.5), Inches(0.65))
    ftf = fbox.text_frame
    ftf.word_wrap = True
    fp1 = ftf.paragraphs[0]
    fp1.text = "Programme: BCA (Artificial Intelligence & Data Science)   |   Section: B   |   Course: NLP (ENSP302)"
    fp1.font.size = Pt(11.5)
    fp1.font.color.rgb = RGBColor(226, 232, 240)
    fp1.space_after = Pt(2)
    fp2 = ftf.add_paragraph()
    fp2.text = "Faculty Mentor: Mr. Kavish   |   Developed Model: Sentiview AI"
    fp2.font.size = Pt(11.5)
    fp2.font.color.rgb = EMERALD

    # Left Banner: GitHub Repository Link
    add_card(s1, Inches(1.3), Inches(6.15), Inches(5.3), Inches(0.85), bg_color=RGBColor(15, 23, 42), border_color=BLUE)
    gbox = s1.shapes.add_textbox(Inches(1.4), Inches(6.2), Inches(5.1), Inches(0.75))
    gtf = gbox.text_frame
    gtf.word_wrap = True
    gp1 = gtf.paragraphs[0]
    gp1.text = "🔗 GITHUB REPOSITORY (OPEN SOURCE):"
    gp1.font.size = Pt(10.5)
    gp1.font.bold = True
    gp1.font.color.rgb = BLUE
    gp1.space_after = Pt(2)
    gp2 = gtf.add_paragraph()
    gr2 = gp2.add_run()
    gr2.text = "https://github.com/bhavyarattan21/Sentiment-Analysis"
    gr2.font.size = Pt(9)
    gr2.font.bold = True
    gr2.font.color.rgb = WHITE
    gr2.hyperlink.address = "https://github.com/bhavyarattan21/Sentiment-Analysis"

    # Right Banner: Google Drive Working Video Demo Link
    add_card(s1, Inches(6.8), Inches(6.15), Inches(5.3), Inches(0.85), bg_color=RGBColor(15, 23, 42), border_color=EMERALD)
    vbox = s1.shapes.add_textbox(Inches(6.9), Inches(6.2), Inches(5.1), Inches(0.75))
    vtf = vbox.text_frame
    vtf.word_wrap = True
    vp1 = vtf.paragraphs[0]
    vp1.text = "🎥 LIVE WORKING VIDEO (GOOGLE DRIVE):"
    vp1.font.size = Pt(10.5)
    vp1.font.bold = True
    vp1.font.color.rgb = EMERALD
    vp1.space_after = Pt(2)
    vp2 = vtf.add_paragraph()
    vr2 = vp2.add_run()
    vr2.text = "https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing"
    vr2.font.size = Pt(8.5)
    vr2.font.bold = True
    vr2.font.color.rgb = WHITE
    vr2.hyperlink.address = "https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing"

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

    script_dir = os.path.dirname(os.path.abspath(__file__))
    presentation_dir = os.path.dirname(script_dir)
    root_dir = os.path.dirname(presentation_dir)
    analysis_dir = os.path.join(presentation_dir, "analysis_images")
    shots_dir = os.path.join(presentation_dir, "working_screenshots")
    pres_folder = os.path.join(presentation_dir, "presentation")
    os.makedirs(pres_folder, exist_ok=True)

    chart_path = os.path.join(analysis_dir, "model_comparison.png")
    if not os.path.exists(chart_path):
        chart_path = os.path.join(root_dir, "Project_1_Sentiment_Analysis", "models", "model_comparison.png")
    if os.path.exists(chart_path):
        s9.shapes.add_picture(chart_path, Inches(7.1), Inches(1.8), width=Inches(5.4))
    else:
        add_card(s9, Inches(7.1), Inches(1.8), Inches(5.4), Inches(4.8), bg_color=LIGHT_BLUE)

    # ==================== SLIDE 10: GUI System Overview ====================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "GUI Architecture: Sentiview AI Streamlit Application")

    add_card(s10, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b10a = s10.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf10a = b10a.text_frame
    tf10a.word_wrap = True

    p = tf10a.paragraphs[0]
    p.text = "Interactive GUI Architecture"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts10a = [
        "1. Multi-Tab Navigation: 4 specialized modules covering Live Predictor, Batch Ingestion, Model Analytics, and Capstone Methodology.",
        "2. Clean System Telemetry: Sidebar surfaces live engine health, 5,000 N-gram feature count, <15ms latency, and 4 benchmark KPIs.",
        "3. Adaptive Dark/Light Mode: Fully responsive modern interface optimized for desktop and mobile displays.",
        "4. Transparent NLP Pipeline: Displays raw text, cleaned tokens, class probabilities, and XAI feature attributions in real time.",
        "5. Zero-Latency Local Inference: Executes entirely on local CPU without cloud API latency or external token costs."
    ]
    for pt in pts10a:
        p = tf10a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(12)
        p.font.color.rgb = SLATE
        p.space_after = Pt(5)

    p_vid = tf10a.add_paragraph()
    p_vid.space_before = Pt(6)
    p_vid.text = "🎥 Live Working Video: "
    p_vid.font.bold = True
    p_vid.font.size = Pt(11)
    p_vid.font.color.rgb = BLUE
    r_vid = p_vid.add_run()
    r_vid.text = "Watch on Google Drive (Click Here)"
    r_vid.font.bold = True
    r_vid.font.size = Pt(11)
    r_vid.font.color.rgb = RGBColor(37, 99, 235)
    r_vid.hyperlink.address = "https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing"

    gui_infographic = os.path.join(analysis_dir, "gui_features_infographic.png")
    if os.path.exists(gui_infographic):
        s10.shapes.add_picture(gui_infographic, Inches(6.8), Inches(1.8), width=Inches(5.7))
    else:
        add_card(s10, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8), bg_color=LIGHT_BLUE)

    # Screenshots
    img_w1 = os.path.join(shots_dir, "01_live_predictor_input.png")
    img_w2 = os.path.join(shots_dir, "02_live_prediction_results.png")
    img_w3 = os.path.join(shots_dir, "03_batch_dataset_upload.jpg")
    img_w4 = os.path.join(shots_dir, "04_batch_analytics_distribution.png")
    img_w5 = os.path.join(shots_dir, "05_model_analytics_benchmark.jpg")

    # ==================== SLIDE 11: Live Working - Single Review Predictor (Tab 1) ====================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Live Working Demo: Single Review Predictor & Presets (Tab 1)", "SYSTEM DEMONSTRATION & VERIFICATION")

    add_card(s11, Inches(0.8), Inches(1.8), Inches(4.8), Inches(4.8))
    b11a = s11.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(4.4), Inches(4.4))
    tf11a = b11a.text_frame
    tf11a.word_wrap = True

    p = tf11a.paragraphs[0]
    p.text = "Tab 1: Live Sentiment Predictor"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(8)

    pts11_work = [
        "1. Instant Sample Loading: Pre-loaded 1-click preset buttons ('Load Positive Movie Review', 'Load Negative Product Review', 'Load Neutral Experience').",
        "2. Custom Text Ingestion: Large interactive text area accepting arbitrary critiques, tweets, or product feedback.",
        "3. Live System Telemetry: Sidebar displays live model specifications (100.0% benchmark accuracy, 1.0000 F1, 5,000 N-Grams, <15ms latency).",
        "4. Interactive Trigger: High-visibility 'Predict Sentiment' action button initiating hybrid classification."
    ]
    for pt in pts11_work:
        p = tf11a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    if os.path.exists(img_w1):
        s11.shapes.add_picture(img_w1, Inches(5.9), Inches(1.8), width=Inches(6.6))
        # Caption card below
        add_card(s11, Inches(5.9), Inches(5.0), Inches(6.6), Inches(1.6), bg_color=LIGHT_BLUE, border_color=BLUE)
        b_c11 = s11.shapes.add_textbox(Inches(6.1), Inches(5.1), Inches(6.2), Inches(1.4))
        tf_c11 = b_c11.text_frame
        tf_c11.word_wrap = True
        pc11 = tf_c11.paragraphs[0]
        pc11.text = "Live Screenshot 1: Sentiview AI Main Predictor Interface"
        pc11.font.size = Pt(12)
        pc11.font.bold = True
        pc11.font.color.rgb = BLUE
        pc11_b = tf_c11.add_paragraph()
        pc11_b.text = "Features clean telemetry sidebar, course metadata (ENSP302), quick demo presets, and full responsive dark layout."
        pc11_b.font.size = Pt(10.5)
        pc11_b.font.color.rgb = SLATE

        pc11_link = tf_c11.add_paragraph()
        pc11_link.space_before = Pt(3)
        pc11_link.text = "▶ Live Working Video Demo: "
        pc11_link.font.bold = True
        pc11_link.font.size = Pt(10)
        pc11_link.font.color.rgb = RGBColor(16, 185, 129)
        r_link = pc11_link.add_run()
        r_link.text = "Google Drive Working Video (Click to Watch)"
        r_link.font.bold = True
        r_link.font.size = Pt(10)
        r_link.font.color.rgb = BLUE
        r_link.hyperlink.address = "https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing"

    # ==================== SLIDE 12: Live Working - Real-Time Inference & Explainability ====================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Live Working Demo: Inference, Probabilities & XAI (Tab 1)", "SYSTEM DEMONSTRATION & VERIFICATION")

    add_card(s12, Inches(0.8), Inches(1.8), Inches(4.8), Inches(4.8))
    b12a = s12.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(4.4), Inches(4.4))
    tf12a = b12a.text_frame
    tf12a.word_wrap = True

    p = tf12a.paragraphs[0]
    p.text = "Prediction Output & Explainability"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(8)

    pts12_work = [
        "1. Verified Test Input: 'The movie was amazing' entered into live inference engine.",
        "2. Predicted Class Badge: Green POSITIVE indicator with confidence score (55.92%).",
        "3. Probability Distribution: Bar chart depicting exact probability mass across Negative (20%), Neutral (22%), and Positive (58%).",
        "4. Preprocessing Breakdown: Displays cleaned pipeline string ('movie amazing') and tokenized list ['movie', 'amazing'].",
        "5. Explainability (XAI): Highlights keyword influence driving model decision."
    ]
    for pt in pts12_work:
        p = tf12a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    if os.path.exists(img_w2):
        s12.shapes.add_picture(img_w2, Inches(5.9), Inches(1.8), width=Inches(6.6))

    # ==================== SLIDE 13: Live Working - Batch File Analysis (Tab 2) ====================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Live Working Demo: Batch CSV File Ingestion (Tab 2)", "SYSTEM DEMONSTRATION & VERIFICATION")

    add_card(s13, Inches(0.8), Inches(1.8), Inches(4.8), Inches(4.8))
    b13a = s13.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(4.4), Inches(4.4))
    tf13a = b13a.text_frame
    tf13a.word_wrap = True

    p = tf13a.paragraphs[0]
    p.text = "Tab 2: Mass Dataset Ingestion"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(8)

    pts13_work = [
        "1. Large File Drag-and-Drop: Uploaded real-world CSV file 'movie_reviews_test.csv' (1.4MB).",
        "2. Built-in Demo Generator: 1-click 'Load Demo Batch Dataset (50 Samples)' button for live evaluations.",
        "3. Instant Dataset Preview: Displays 400 loaded rows with columns 'class' and 'text' before processing.",
        "4. One-Click Batch Classifier: 'Run Batch Classification' triggers multi-threaded scoring across all rows."
    ]
    for pt in pts13_work:
        p = tf13a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    if os.path.exists(img_w3):
        s13.shapes.add_picture(img_w3, Inches(5.9), Inches(1.8), width=Inches(6.6))
        add_card(s13, Inches(5.9), Inches(5.0), Inches(6.6), Inches(1.6), bg_color=LIGHT_BLUE, border_color=BLUE)
        b_c13 = s13.shapes.add_textbox(Inches(6.1), Inches(5.1), Inches(6.2), Inches(1.4))
        tf_c13 = b_c13.text_frame
        tf_c13.word_wrap = True
        pc13 = tf_c13.paragraphs[0]
        pc13.text = "Live Screenshot 2: Batch CSV Ingestion & Pre-Run Preview"
        pc13.font.size = Pt(12)
        pc13.font.bold = True
        pc13.font.color.rgb = BLUE
        pc13_b = tf_c13.add_paragraph()
        pc13_b.text = "Successfully loaded 400 review records ready for batch sentiment scoring."
        pc13_b.font.size = Pt(10.5)
        pc13_b.font.color.rgb = SLATE

    # ==================== SLIDE 14: Live Working - Batch Results & Distribution Analytics ====================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Live Working Demo: Batch Analytics & Export (Tab 2)", "SYSTEM DEMONSTRATION & VERIFICATION")

    add_card(s14, Inches(0.8), Inches(1.8), Inches(4.8), Inches(4.8))
    b14a = s14.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(4.4), Inches(4.4))
    tf14a = b14a.text_frame
    tf14a.word_wrap = True

    p = tf14a.paragraphs[0]
    p.text = "Batch Execution & Analytics"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(8)

    pts14_work = [
        "1. Instant Processing: Successfully processed 400 reviews through the full TF-IDF hybrid pipeline.",
        "2. Corpus Breakdown Metrics: Positive Reviews: 268 (67.0%), Negative: 51 (12.8%), Neutral: 81 (20.2%).",
        "3. Visual Sentiment Distribution: Dynamic bar chart depicting corpus sentiment ratios.",
        "4. Sample Predictions Table: Displays live classified text alongside confidence scores.",
        "5. One-Click Report Export: 'Download Classified CSV Report' button generates annotated CSV file."
    ]
    for pt in pts14_work:
        p = tf14a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    if os.path.exists(img_w4):
        s14.shapes.add_picture(img_w4, Inches(5.9), Inches(1.8), width=Inches(6.6))
        add_card(s14, Inches(5.9), Inches(5.0), Inches(6.6), Inches(1.6), bg_color=LIGHT_BLUE, border_color=BLUE)
        b_c14 = s14.shapes.add_textbox(Inches(6.1), Inches(5.1), Inches(6.2), Inches(1.4))
        tf_c14 = b_c14.text_frame
        tf_c14.word_wrap = True
        pc14 = tf_c14.paragraphs[0]
        pc14.text = "Live Screenshot 3: Batch Classification Outcome & Metrics"
        pc14.font.size = Pt(12)
        pc14.font.bold = True
        pc14.font.color.rgb = BLUE
        pc14_b = tf_c14.add_paragraph()
        pc14_b.text = "400 reviews scored with 67% Positive, 12.8% Negative, 20.2% Neutral distribution."
        pc14_b.font.size = Pt(10.5)
        pc14_b.font.color.rgb = SLATE

    # ==================== SLIDE 15: Live Working - In-App Model Analytics & Benchmark (Tab 3) ====================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Live Working Demo: In-App Model Benchmark & KPIs (Tab 3)", "SYSTEM DEMONSTRATION & VERIFICATION")

    add_card(s15, Inches(0.8), Inches(1.8), Inches(4.8), Inches(4.8))
    b15a = s15.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(4.4), Inches(4.4))
    tf15a = b15a.text_frame
    tf15a.word_wrap = True

    p = tf15a.paragraphs[0]
    p.text = "Tab 3: Model Benchmark Audit"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(8)

    pts15_work = [
        "1. Live Top KPI Cards: Deployed 'Logistic Reg', 100.0% Hold-Out Accuracy, 1.0000 Weighted F1, 720 Samples test volume.",
        "2. Comparative Model Benchmark Table: Cross-architecture table comparing Multinomial Naive Bayes, Logistic Regression, Linear SVM, and Random Forest.",
        "3. Live Transparency: Evaluators can inspect confusion matrix, precision, recall, and accuracy without leaving the web browser.",
        "4. Defense Verification: Demonstrates that the model was trained, tested, and validated with empirical rigor."
    ]
    for pt in pts15_work:
        p = tf15a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = SLATE
        p.space_after = Pt(6)

    if os.path.exists(img_w5):
        s15.shapes.add_picture(img_w5, Inches(5.9), Inches(1.8), width=Inches(6.6))
        add_card(s15, Inches(5.9), Inches(5.0), Inches(6.6), Inches(1.6), bg_color=LIGHT_BLUE, border_color=BLUE)
        b_c15 = s15.shapes.add_textbox(Inches(6.1), Inches(5.1), Inches(6.2), Inches(1.4))
        tf_c15 = b_c15.text_frame
        tf_c15.word_wrap = True
        pc15 = tf_c15.paragraphs[0]
        pc15.text = "Live Screenshot 4: In-App Benchmark Metrics & KPI Cards"
        pc15.font.size = Pt(12)
        pc15.font.bold = True
        pc15.font.color.rgb = BLUE
        pc15_b = tf_c15.add_paragraph()
        pc15_b.text = "4-model comparative benchmark table and KPI cards on 720 hold-out test samples."
        pc15_b.font.size = Pt(10.5)
        pc15_b.font.color.rgb = SLATE

    # ==================== SLIDE 16: Live Video & GitHub Repository Proof ====================
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "Live Working Video & GitHub Codebase Verification", "OFFICIAL VERIFICATION & SYSTEM DEFENSE")

    add_card(s16, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=WHITE, border_color=BLUE)
    b16a = s16.shapes.add_textbox(Inches(1.0), Inches(1.95), Inches(5.2), Inches(4.5))
    tf16a = b16a.text_frame
    tf16a.word_wrap = True

    p = tf16a.paragraphs[0]
    p.text = "Official Project Deliverables"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(6)

    # 1. Drive Video Box
    add_card(s16, Inches(1.0), Inches(2.6), Inches(5.2), Inches(1.75), bg_color=RGBColor(15, 23, 42), border_color=EMERALD)
    b_link = s16.shapes.add_textbox(Inches(1.1), Inches(2.65), Inches(5.0), Inches(1.6))
    tf_link = b_link.text_frame
    tf_link.word_wrap = True
    pl1 = tf_link.paragraphs[0]
    pl1.text = "🎥 1. LIVE WORKING VIDEO DEMO (GOOGLE DRIVE):"
    pl1.font.size = Pt(11)
    pl1.font.bold = True
    pl1.font.color.rgb = EMERALD
    pl1.space_after = Pt(2)
    pl2 = tf_link.add_paragraph()
    r_pl2 = pl2.add_run()
    r_pl2.text = "https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing"
    r_pl2.font.size = Pt(8.5)
    r_pl2.font.bold = True
    r_pl2.font.color.rgb = WHITE
    r_pl2.hyperlink.address = "https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing"
    pl3 = tf_link.add_paragraph()
    pl3.text = "Features full screen recording of live predictions, batch CSV scoring, and model benchmarks."
    pl3.font.size = Pt(9)
    pl3.font.color.rgb = RGBColor(203, 213, 225)

    # 2. GitHub Repo Box
    add_card(s16, Inches(1.0), Inches(4.55), Inches(5.2), Inches(1.85), bg_color=RGBColor(15, 23, 42), border_color=BLUE)
    b_gh = s16.shapes.add_textbox(Inches(1.1), Inches(4.6), Inches(5.0), Inches(1.7))
    tf_gh = b_gh.text_frame
    tf_gh.word_wrap = True
    pgh1 = tf_gh.paragraphs[0]
    pgh1.text = "🔗 2. OFFICIAL GITHUB REPOSITORY (OPEN SOURCE):"
    pgh1.font.size = Pt(11)
    pgh1.font.bold = True
    pgh1.font.color.rgb = BLUE
    pgh1.space_after = Pt(2)
    pgh2 = tf_gh.add_paragraph()
    r_gh = pgh2.add_run()
    r_gh.text = "https://github.com/bhavyarattan21/Sentiment-Analysis"
    r_gh.font.size = Pt(9.5)
    r_gh.font.bold = True
    r_gh.font.color.rgb = WHITE
    r_gh.hyperlink.address = "https://github.com/bhavyarattan21/Sentiment-Analysis"
    pgh3 = tf_gh.add_paragraph()
    pgh3.text = "Contains complete clean code, trained models (.pkl), datasets, and documentation."
    pgh3.font.size = Pt(9)
    pgh3.font.color.rgb = RGBColor(203, 213, 225)

    add_card(s16, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b16b = s16.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf16b = b16b.text_frame
    tf16b.word_wrap = True

    p = tf16b.paragraphs[0]
    p.text = "Demonstrated System Workflows"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts16_vid = [
        "1. Live Review Testing: Demonstrates instant prediction using preset buttons and free-form custom critiques.",
        "2. Probability Meter: Live calculation of 3-class posterior distribution bar chart across Negative, Neutral, and Positive.",
        "3. Pipeline Transparency: Step-by-step display of HTML noise removal, custom negation preservation, and tokenization.",
        "4. Explainable AI (XAI): Highlights influential TF-IDF keyword tokens driving classification.",
        "5. Batch CSV Upload: Ingestion of 1.4MB dataset previewing 400 reviews and immediate batch scoring.",
        "6. In-App Benchmark Audit: Real-time inspection of 4-model comparative matrix and confusion matrix."
    ]
    for pt in pts16_vid:
        p = tf16b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = SLATE
        p.space_after = Pt(5)

    # ==================== SLIDE 17: Error Analysis & Challenges ====================
    s17 = prs.slides.add_slide(blank_layout)
    add_header(s17, "Error Analysis, Challenges & Technical Limitations")

    add_card(s17, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b17a = s17.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf17a = b17a.text_frame
    tf17a.word_wrap = True

    p = tf17a.paragraphs[0]
    p.text = "Key Technical Challenges Solved"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts17a = [
        "1. The Negation Trap: Standard NLTK stopwords remove 'not', converting 'not good' into 'good' (false positive). Solved by building a sentiment-preserving stopword filter.",
        "2. Colloquial False Negatives: Solved via Adaptive Hybrid Engine combining TF-IDF and sentiment polarity priors.",
        "3. Neutral Boundary Ambiguity: Differentiating truly neutral statements from mild praise or complaints. Solved via balanced training and TF-IDF bigrams.",
        "4. Noise & HTML Scraping Artifacts: Handled via regex sanitization decoding entities and stripping break tags."
    ]
    for pt in pts17a:
        p = tf17a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    add_card(s17, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b17b = s17.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf17b = b17b.text_frame
    tf17b.word_wrap = True

    p = tf17b.paragraphs[0]
    p.text = "Known Edge Cases & Limitations"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts17b = [
        "1. Deep Sarcasm & Irony: Sentences like 'Oh brilliant, another software update that crashed my entire system' require contextual transformer attention.",
        "2. Mixed Multi-Topic Reviews: Reviews where the acting was great but the plot was bad benefit from Aspect-Based Sentiment Analysis (ABSA).",
        "3. Out-of-Vocabulary Slang: Modern evolving internet slang requires periodic vocabulary retraining and embedding updates.",
        "4. Domain Shift: Movie-trained models need fine-tuning when transferred to medical or financial texts."
    ]
    for pt in pts17b:
        p = tf17b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    # ==================== SLIDE 18: Conclusion & Future Scope ====================
    s18 = prs.slides.add_slide(blank_layout)
    add_header(s18, "Conclusion, Key Learnings & Future Roadmap")

    add_card(s18, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b18a = s18.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf18a = b18a.text_frame
    tf18a.word_wrap = True

    p = tf18a.paragraphs[0]
    p.text = "Project Summary & Key Learnings"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(10)

    pts18a = [
        "Complete End-to-End Success: Successfully developed a production-ready NLP application fulfilling all 10 Capstone stages.",
        "Significance of Preprocessing: Feature quality and negation retention proved more critical than model complexity alone.",
        "Interactive Deployment: Streamlit bridges the gap between raw machine learning models and end-user accessibility.",
        "Live Video Demonstration: Full operational workflow recorded and available on Google Drive.",
        "GitHub Open-Source Repository: Published at https://github.com/bhavyarattan21/Sentiment-Analysis with full documentation, artifacts, and notebooks."
    ]
    for pt in pts18a:
        p = tf18a.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    add_card(s18, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8), bg_color=LIGHT_BLUE, border_color=BLUE)
    b18b = s18.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.0), Inches(4.4))
    tf18b = b18b.text_frame
    tf18b.word_wrap = True

    p = tf18b.paragraphs[0]
    p.text = "Future Roadmap"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.space_after = Pt(10)

    pts18b = [
        "1. Transformer Embeddings: Fine-tune BERT / RoBERTa for deep contextual syntax and sarcasm comprehension.",
        "2. Aspect-Based Sentiment Analysis (ABSA): Extract sentiment per attribute (e.g. camera, battery, customer service).",
        "3. Multilingual Support: Extend to multilingual customer reviews using XLM-RoBERTa representations.",
        "4. REST API Endpoint: Wrap inference in FastAPI for mobile app integration and cloud deployment."
    ]
    for pt in pts18b:
        p = tf18b.add_paragraph()
        p.text = f"• {pt}"
        p.font.size = Pt(13)
        p.font.color.rgb = SLATE
        p.space_after = Pt(8)

    # Save presentation to presentation folder and parent Presentation folder
    output_path = os.path.join(pres_folder, "NLP_Capstone_Presentation.pptx")
    parent_output_path = os.path.join(presentation_dir, "NLP_Capstone_Presentation.pptx")

    try:
        prs.save(output_path)
        print(f"PowerPoint Presentation saved successfully at: {output_path}")
    except Exception as e:
        print(f"Error saving to presentation folder: {e}")

    try:
        prs.save(parent_output_path)
        print(f"PowerPoint Presentation saved successfully at: {parent_output_path}")
    except PermissionError:
        print(f"[NOTE] '{parent_output_path}' is open in PowerPoint. Fresh copy saved in '{output_path}'.")

if __name__ == "__main__":
    create_deck()
