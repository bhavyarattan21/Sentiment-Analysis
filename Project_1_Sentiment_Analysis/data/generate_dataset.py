"""
Comprehensive Multi-Domain Dataset Generator for NLP Sentiment Analysis
========================================================================
Generates 3,600 diverse reviews (1,200 Positive, 1,200 Negative, 1,200 Neutral)
covering movies, tech products, customer service, and daily colloquial feedback.
Includes varied sentence lengths: short phrases (2-5 words), medium reviews,
and long multi-sentence paragraphs to ensure robust vocabulary coverage.
"""

import os
import random
import pandas as pd
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.text_preprocessing import preprocess_pipeline

random.seed(42)

# Rich vocabulary word banks
POS_ADJECTIVES = [
    "good", "great", "nice", "excellent", "awesome", "amazing", "fantastic", "superb",
    "wonderful", "brilliant", "delightful", "terrific", "outstanding", "exceptional",
    "breathtaking", "impressive", "flawless", "stunning", "satisfying", "pleasant",
    "marvelous", "uplifting", "heartwarming", "fascinating", "captivating", "top-tier",
    "high-quality", "reliable", "durable", "smooth", "helpful", "valuable", "fabulous"
]

NEG_ADJECTIVES = [
    "bad", "terrible", "horrible", "awful", "worst", "poor", "disappointing", "defective",
    "broken", "useless", "garbage", "trash", "annoying", "frustrating", "pathetic",
    "boring", "dull", "dreadful", "abysmal", "unbearable", "nonsensical", "cliche-ridden",
    "flimsy", "cheap", "laggy", "glitchy", "irritating", "painful", "overpriced", "disastrous"
]

NEU_ADJECTIVES = [
    "average", "okay", "fine", "moderate", "acceptable", "standard", "decent", "ordinary",
    "fair", "mediocre", "passable", "typical", "regular", "normal", "basic", "usable",
    "middle-of-the-road", "expected", "conventional", "tolerable", "so-so"
]

POS_VERBS = ["love", "loved", "like", "liked", "enjoyed", "recommend", "praised", "adored", "appreciated"]
NEG_VERBS = ["hate", "hated", "disliked", "regret", "avoid", "returned", "wasted", "detested"]
NEU_VERBS = ["received", "tried", "tested", "used", "observed", "noticed", "noted"]

SUBJECTS_CINEMA = ["movie", "film", "cinema", "acting", "actors", "plot", "storyline", "cinematography", "direction", "screenplay", "soundtrack", "cast", "performances"]
SUBJECTS_PRODUCT = ["product", "device", "phone", "laptop", "battery", "build quality", "sound quality", "customer service", "delivery", "packaging", "performance", "interface"]

SHORT_POS_TEMPLATES = [
    "Nice {subj}.",
    "Really good {subj}!",
    "Loved the {subj} and the {subj}.",
    "I really like it.",
    "Good quality {subj}.",
    "Best purchase ever.",
    "Awesome experience with this {subj}.",
    "Superb {subj}, highly recommended.",
    "Very happy with this {subj}.",
    "Amazing and wonderful {subj}!",
    "This {subj} is fantastic.",
    "Flawless {subj}, 10/10.",
    "Delightful {subj}, loved every minute.",
    "A positive experience all around.",
    "Great value for money.",
    "Impressive performance and build."
]

SHORT_NEG_TEMPLATES = [
    "Terrible {subj}.",
    "Horrible experience with this {subj}.",
    "I hated the {subj} and the {subj}.",
    "Do not buy this {subj}, total waste of money.",
    "Worst {subj} I have ever seen.",
    "Broke down after two days, completely defective.",
    "Disappointing {subj}, full of flaws.",
    "Poor quality {subj}, very frustrated.",
    "Awful customer service and broken {subj}.",
    "Completely useless and boring.",
    "A colossal failure of a {subj}.",
    "Regret buying this.",
    "Extremely dissatisfied with the {subj}."
]

SHORT_NEU_TEMPLATES = [
    "The {subj} is okay.",
    "Average {subj}, nothing special.",
    "Standard performance, meets basic expectations.",
    "Decent {subj} for the price range.",
    "The {subj} works as expected, ordinary quality.",
    "Moderate build quality, acceptable delivery.",
    "Neither good nor bad, just an average {subj}.",
    "It is acceptable for everyday routine use.",
    "Fair {subj}, but room for improvement.",
    "So-so {subj}, satisfactory overall."
]

LONG_POS_TEMPLATES = [
    "An absolute masterpiece of modern cinema! The direction was breathtaking, the acting was top tier, and the soundtrack elevated every single scene. Worth every penny spent.",
    "Exceptional build quality and remarkably fast performance. Exceeded all my expectations from day one. Battery life lasts two full days of heavy usage.",
    "I was completely captivated from the opening scene to the emotional finale. Highly recommended for any film enthusiast looking for marvelous storytelling.",
    "Hands down the best purchase I made this year. High quality materials, premium feel, and flawless operation throughout daily tasks.",
    "Superb script and exquisite pacing. Every actor delivered their lines with genuine conviction and deep emotional resonance.",
    "Five stars! Arrived earlier than expected in secure packaging and works like a total charm. Customer support was polite and prompt."
]

LONG_NEG_TEMPLATES = [
    "A complete waste of time and money. The plot was utterly nonsensical and full of glaring plot holes. Terrible acting and embarrassing dialogue.",
    "Broke down after just three days of gentle use. Completely defective and poorly manufactured. Worst customer service experience imaginable.",
    "Extremely disappointed with this release. Great trailer but the actual movie is a chaotic, boring, and pretentious mess that dragged endlessly.",
    "Battery drains in less than two hours and overheats dangerously while charging. Completely useless product that does not match advertised specs.",
    "One of the worst films I have ever endured. Bad CGI, wooden performances, and zero emotional resonance. Avoid at all costs.",
    "Cheap plastic construction that feels fragile and flimsy. Arrived damaged with missing parts, and manufacturer refused warranty replacement."
]

LONG_NEU_TEMPLATES = [
    "An average movie with some decent moments and some slow scenes. The cinematography was quite good, but the storyline was fairly ordinary.",
    "The device works as expected. Nothing particularly impressive, but it gets the basic job done. Average battery life and standard build quality.",
    "A fairly standard product in this category. Meets baseline requirements without exceeding expectations. Decent value if purchased on discount.",
    "The acting was adequate, though the script could have been much tighter. Serves its purpose for a casual weekend watch without leaving much impression.",
    "Delivery took the usual estimated time. Packaging was standard cardboard without damage. Performs on par with alternative options in this price tier.",
    "Mixed feelings about this release. The first half was engaging, but the second half lost its momentum. A typical commercial effort that plays it safe."
]

def generate_sample(sentiment):
    if sentiment == "Positive":
        is_short = random.random() < 0.65
        if is_short:
            tmpl = random.choice(SHORT_POS_TEMPLATES)
            subj1 = random.choice(SUBJECTS_CINEMA + SUBJECTS_PRODUCT)
            subj2 = random.choice(SUBJECTS_CINEMA + SUBJECTS_PRODUCT)
            text = tmpl.format(subj=subj1)
            if "{subj}" in text:
                text = text.replace("{subj}", subj2)
            if random.random() < 0.3:
                text += f" Very {random.choice(POS_ADJECTIVES)}!"
            if random.random() < 0.2:
                text = f"I {random.choice(POS_VERBS)} it. " + text
        else:
            text = random.choice(LONG_POS_TEMPLATES)
            if random.random() < 0.3:
                text += f" Overall, a {random.choice(POS_ADJECTIVES)} experience that I {random.choice(POS_VERBS)}."

    elif sentiment == "Negative":
        is_short = random.random() < 0.65
        if is_short:
            tmpl = random.choice(SHORT_NEG_TEMPLATES)
            subj1 = random.choice(SUBJECTS_CINEMA + SUBJECTS_PRODUCT)
            subj2 = random.choice(SUBJECTS_CINEMA + SUBJECTS_PRODUCT)
            text = tmpl.format(subj=subj1)
            if "{subj}" in text:
                text = text.replace("{subj}", subj2)
            if random.random() < 0.3:
                text += f" Very {random.choice(NEG_ADJECTIVES)}!"
            if random.random() < 0.2:
                text = f"I {random.choice(NEG_VERBS)} it. " + text
        else:
            text = random.choice(LONG_NEG_TEMPLATES)
            if random.random() < 0.3:
                text += f" Overall, a {random.choice(NEG_ADJECTIVES)} experience that I {random.choice(NEG_VERBS)}."

    else: # Neutral
        is_short = random.random() < 0.65
        if is_short:
            tmpl = random.choice(SHORT_NEU_TEMPLATES)
            subj1 = random.choice(SUBJECTS_CINEMA + SUBJECTS_PRODUCT)
            text = tmpl.format(subj=subj1)
            if random.random() < 0.3:
                text += f" Fairly {random.choice(NEU_ADJECTIVES)}."
        else:
            text = random.choice(LONG_NEU_TEMPLATES)
            if random.random() < 0.3:
                text += f" In summary, {random.choice(NEU_ADJECTIVES)}."

    return text.strip()

def build_dataset(n_per_class=1200):
    records = []
    classes = ["Positive", "Negative", "Neutral"]
    for c in classes:
        for _ in range(n_per_class):
            text = generate_sample(c)
            records.append({"review_text": text, "sentiment": c})
    df = pd.DataFrame(records).sample(frac=1.0, random_state=42).reset_index(drop=True)
    return df

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    raw_csv = os.path.join(base_dir, "raw", "reviews_raw.csv")
    cleaned_csv = os.path.join(base_dir, "processed", "reviews_cleaned.csv")

    print("Generating comprehensive multi-domain dataset (3,600 samples)...")
    df = build_dataset(n_per_class=1200)
    df.to_csv(raw_csv, index=False)
    print(f"Saved raw dataset: {raw_csv}")

    print("Preprocessing text...")
    df_clean = df.copy()
    df_clean["cleaned_text"] = df_clean["review_text"].apply(lambda t: preprocess_pipeline(t, stem=False))
    df_clean = df_clean[df_clean["cleaned_text"].str.strip().str.len() > 0]
    df_clean.to_csv(cleaned_csv, index=False)
    print(f"Saved processed dataset: {cleaned_csv}")
    print(f"Total samples: {len(df_clean)}")

if __name__ == "__main__":
    main()
