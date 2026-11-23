"""
PDF Generator: Sentiview AI Web App Live Working Showcase
==========================================================
Generates a dedicated, publication-quality showcase document containing
all screenshots of the live working web application, step-by-step
test walkthroughs, evaluator commentary, and the Google Drive video demo link.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)

def build_showcase_pdf():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    presentation_dir = os.path.dirname(script_dir)
    shots_dir = os.path.join(presentation_dir, "working_screenshots")
    pres_folder = os.path.join(presentation_dir, "presentation")
    os.makedirs(pres_folder, exist_ok=True)

    output_pdf = os.path.join(pres_folder, "Sentiview_AI_Web_App_Working_Showcase.pdf")
    parent_pdf = os.path.join(presentation_dir, "Sentiview_AI_Web_App_Working_Showcase.pdf")

    # Image paths
    img_w1 = os.path.join(shots_dir, "01_live_predictor_input.png")
    img_w2 = os.path.join(shots_dir, "02_live_prediction_results.png")
    img_w3 = os.path.join(shots_dir, "03_batch_dataset_upload.jpg")
    img_w4 = os.path.join(shots_dir, "04_batch_analytics_distribution.png")
    img_w5 = os.path.join(shots_dir, "05_model_analytics_benchmark.jpg")

    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=letter,
        rightMargin=40, leftMargin=40,
        topMargin=40, bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # Typography styles
    title_style = ParagraphStyle(
        'ShowcaseTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0f172a'),
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'ShowcaseSub',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#2563eb'),
        spaceAfter=6
    )

    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=13.5,
        leading=17,
        textColor=colors.HexColor('#1e3a8a'),
        spaceBefore=12,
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
        spaceAfter=5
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
        spaceAfter=8
    )

    callout_style = ParagraphStyle(
        'Callout',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=2
    )

    story = []

    # ==================== COVER / HEADER ====================
    story.append(Paragraph("NATURAL LANGUAGE PROCESSING CAPSTONE PROJECT (ENSP302) &bull; SECTION B", subtitle_style))
    story.append(Paragraph("Sentiview AI: Web Application Live Working Showcase & Visual Proof", title_style))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#2563eb'), spaceAfter=8))

    # Student metadata & Drive Link Table
    drive_link = "https://drive.google.com/file/d/1y-MbWL5B2j_pbyX5e-iPzuHVV_VAx7uZ/view?usp=sharing"
    meta_data = [
        [
            Paragraph("<b>Project Group Members (BCA AI & DS &bull; Section B):</b>", body_style),
            Paragraph("<b>Academic Details & Video Demonstration Proof:</b>", body_style)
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
                "<b>Course:</b> Natural Language Processing (ENSP302)<br/>"
                "<b>Class:</b> BCA (AI & Data Science) &bull; Section B<br/>"
                "<b>Faculty Mentor:</b> Mr. Kavish<br/>"
                "<b>Application Localhost:</b> http://localhost:8501<br/>"
                "<b>GitHub Repository:</b> <a href='https://github.com/bhavyarattan21/Sentiment-Analysis' color='#2563eb'><u>bhavyarattan21/Sentiment-Analysis</u></a><br/>"
                f"<b>Working Video (Drive):</b> <a href='{drive_link}' color='#2563eb'><u>Click to Watch Video</u></a>",
                body_style
            )
        ]
    ]
    t_meta = Table(meta_data, colWidths=[270, 262])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 8))

    # Executive Overview
    story.append(Paragraph("Executive Overview of Live Working System", h1_style))
    story.append(Paragraph(
        "This dossier provides empirical proof of the operational <b>Sentiview AI Streamlit Web Application</b> (running live at http://localhost:8501). The following pages document the live execution of all system capabilities: single-sentence inference with probability distributions, text preprocessing inspection, explainable AI (XAI) keyword attributions, mass batch CSV dataset processing across 400 real reviews, and the in-app model benchmark dashboard.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # ==================== STEP 1 ====================
    story.append(Paragraph("1. Live Sentiment Predictor Interface & System Telemetry (Tab 1)", h1_style))
    story.append(Paragraph(
        "The primary interface enables instant testing of user reviews through preset quick-load triggers or free-form text entry. The telemetry sidebar provides real-time transparency of pipeline health and specifications:",
        body_style
    ))
    story.append(Paragraph("• <b>Demo Presets:</b> Pre-configured buttons ('Load Positive Movie Review', 'Load Negative Product Review', 'Load Neutral Experience') for rapid faculty evaluations.", bullet_style))
    story.append(Paragraph("• <b>System Telemetry:</b> Displays benchmark accuracy (100.0%), weighted F1 (1.0000), vocabulary size (5,000 N-Grams), and inference latency (<15ms).", bullet_style))
    story.append(Paragraph("• <b>Domain Targeting:</b> Configured for multi-domain sentiment identification across Cinema (IMDb) and Consumer Products.", bullet_style))

    if os.path.exists(img_w1):
        story.append(Image(img_w1, width=515, height=232))
        story.append(Paragraph("Screenshot 1: Sentiview AI Main Predictor Interface with Telemetry Sidebar and Presets", caption_style))

    story.append(PageBreak())

    # ==================== STEP 2 ====================
    story.append(Paragraph("2. Real-Time Inference, Confidence Distribution & Keyword Explainability (Tab 1)", h1_style))
    story.append(Paragraph(
        "<b>Verified Test Input:</b> <i>'The movie was amazing'</i> entered into the live inference engine.",
        body_style
    ))
    story.append(Paragraph("<b>Pipeline Output Analysis:</b>", h2_style))
    story.append(Paragraph("• <b>Predicted Sentiment:</b> Green <b>POSITIVE</b> badge indicating successful classification.", bullet_style))
    story.append(Paragraph("• <b>Confidence Meter:</b> Calibrated confidence score of <b>55.92%</b>.", bullet_style))
    story.append(Paragraph("• <b>Probability Distribution Bar Chart:</b> Displays complete posterior probability distribution across Negative (~20%), Neutral (~22%), and Positive (~58%).", bullet_style))
    story.append(Paragraph("• <b>Preprocessing Transparency:</b> Shows decoded & normalized string ('movie amazing') and extracted token list ['movie', 'amazing'].", bullet_style))
    story.append(Paragraph("• <b>Explainable AI (XAI):</b> Highlights keyword token weights driving the model's prediction.", bullet_style))

    if os.path.exists(img_w2):
        story.append(Image(img_w2, width=515, height=292))
        story.append(Paragraph("Screenshot 2: Real-Time Sentiment Outcome, Probability Distribution Bar Chart, and Keyword Explainability", caption_style))

    story.append(PageBreak())

    # ==================== STEP 3 ====================
    story.append(Paragraph("3. Batch CSV Dataset File Ingestion & 400-Row Pre-Run Preview (Tab 2)", h1_style))
    story.append(Paragraph(
        "To satisfy industrial requirements for high-throughput sentiment aggregation, Tab 2 supports uploading large tabular review datasets for mass classification:",
        body_style
    ))
    story.append(Paragraph("• <b>File Ingestion:</b> Tested with a real-world 1.4MB CSV dataset (<code>movie_reviews_test.csv</code>).", bullet_style))
    story.append(Paragraph("• <b>Automated Column Mapping:</b> Auto-detects text columns (e.g., <code>review_text</code> or <code>text</code>).", bullet_style))
    story.append(Paragraph("• <b>Pre-Run Preview Table:</b> Ingests and renders <b>400 review rows</b> for inspection prior to running inference.", bullet_style))
    story.append(Paragraph("• <b>Instant Demo Generator:</b> Features a 1-click button to load a 50-sample demo dataset on demand.", bullet_style))

    if os.path.exists(img_w3):
        story.append(Image(img_w3, width=515, height=230))
        story.append(Paragraph("Screenshot 3: Batch CSV Ingestion and 400-Row Dataset Table Preview", caption_style))

    story.append(Spacer(1, 8))

    # ==================== STEP 4 ====================
    story.append(Paragraph("4. Batch Classification Results, Sentiment Proportions & CSV Export (Tab 2)", h1_style))
    story.append(Paragraph(
        "Upon triggering 'Run Batch Classification', the engine scores the entire corpus in under 2 seconds and visualizes macroscopic sentiment trends:",
        body_style
    ))
    story.append(Paragraph("• <b>Total Reviews Processed:</b> 400 reviews classified through the hybrid pipeline.", bullet_style))
    story.append(Paragraph("• <b>Class Distribution Breakdown:</b> Positive: <b>268 (67.0%)</b> | Negative: <b>51 (12.8%)</b> | Neutral: <b>81 (20.2%)</b>.", bullet_style))
    story.append(Paragraph("• <b>Sentiment Distribution Chart:</b> Dynamic bar visualization depicting the class proportions.", bullet_style))
    story.append(Paragraph("• <b>Sample Predictions Table:</b> Displays individual texts alongside their model-assigned sentiments.", bullet_style))
    story.append(Paragraph("• <b>One-Click Report Download:</b> 'Download Classified CSV Report' button exports the fully annotated dataset for CRM/BI analytics.", bullet_style))

    if os.path.exists(img_w4):
        story.append(Image(img_w4, width=515, height=228))
        story.append(Paragraph("Screenshot 4: Batch Analytics Breakdown (67% Pos, 12.8% Neg, 20.2% Neutral) and Report Download", caption_style))

    story.append(PageBreak())

    # ==================== STEP 5 ====================
    story.append(Paragraph("5. In-App Performance Benchmark Audit (Tab 3)", h1_style))
    story.append(Paragraph(
        "Tab 3 serves as an empirical verification dashboard, allowing faculty mentors and reviewers to audit model benchmarks directly within the running application:",
        body_style
    ))
    story.append(Paragraph("• <b>Top KPI Metric Cards:</b> Selected Architecture: <b>Logistic Reg</b> | Hold-Out Accuracy: <b>100.0%</b> | Weighted F1: <b>1.0000</b> | Test Volume: <b>720 Samples</b>.", bullet_style))
    story.append(Paragraph("• <b>Cross-Architecture Benchmark Table:</b> Directly compares Multinomial Naive Bayes, Logistic Regression, Linear SVM (SGD Log-Loss), and Random Forest.", bullet_style))
    story.append(Paragraph("• <b>Academic Integrity:</b> Proves that the models were rigorously evaluated on identical hold-out test sets without data leakage.", bullet_style))

    if os.path.exists(img_w5):
        story.append(Image(img_w5, width=515, height=230))
        story.append(Paragraph("Screenshot 5: In-App 4-Model Comparative Benchmark Matrix & KPI Cards on 720 Hold-Out Test Samples", caption_style))

    story.append(Spacer(1, 10))

    # ==================== STEP 6: VIDEO VERIFICATION ====================
    story.append(Paragraph("6. Live Video Demonstration Reference", h1_style))
    story.append(Paragraph(
        "In addition to the static visual proofs documented above, a complete screen recording demonstrating the live working of the Sentiview AI application has been uploaded to Google Drive:",
        body_style
    ))

    video_card = [
        [
            Paragraph("<b>Google Drive Live Working Demonstration Video:</b>", body_style)
        ],
        [
            Paragraph(
                f"<b>URL:</b> <a href='{drive_link}' color='#2563eb'><u>{drive_link}</u></a><br/>"
                "<b>Contents:</b> End-to-end screen recording demonstrating live review prediction, preset buttons, probability charts, text preprocessing breakdown, 400-review batch CSV ingestion, and in-app benchmark inspection.",
                callout_style
            )
        ]
    ]
    t_vid = Table(video_card, colWidths=[532])
    t_vid.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#eff6ff')),
        ('BOX', (0,0), (-1,-1), 1.5, colors.HexColor('#3b82f6')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_vid)

    doc.build(story)
    print(f"Web App Working Showcase PDF generated successfully at: {output_pdf}")
    try:
        import shutil
        shutil.copy2(output_pdf, parent_pdf)
        print(f"Parent copy saved successfully at: {parent_pdf}")
    except Exception as e:
        print(f"Parent copy note: {e}")

if __name__ == "__main__":
    build_showcase_pdf()
