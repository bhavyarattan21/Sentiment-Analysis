"""
Text Preprocessing Module for Sentiment Analysis
=================================================
Handles text normalization, cleaning, tokenization, stopword removal,
and stemming/lemmatization.
"""

import re
import html
from typing import List, Union

# Comprehensive standard stop words list with sentiment-negating words preserved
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

# Negation words to preserve because they invert sentiment
NEGATION_WORDS = {
    "not", "no", "nor", "never", "neither", "hardly", "scarcely", "barely", "none"
}

# Active stop words: standard minus negation words
SENTIMENT_STOPWORDS = STANDARD_STOPWORDS - NEGATION_WORDS


def clean_text(text: str) -> str:
    """
    Cleans raw text by:
    - Decoding HTML entities
    - Stripping HTML tags
    - Removing URLs and email addresses
    - Normalizing repeated characters (e.g. 'sooooo' -> 'soo')
    - Removing non-alphanumeric noise while preserving sentence punctuation where needed
    - Converting to lowercase
    """
    if not isinstance(text, str):
        return ""

    # Decode HTML entities (&amp;, &lt;, etc.)
    text = html.unescape(text)

    # Remove HTML tags (e.g., <br />, <p>)
    text = re.sub(r'<[^>]+>', ' ', text)

    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', ' ', text)

    # Remove email addresses
    text = re.sub(r'\S+@\S+', ' ', text)

    # Normalize repeated characters (e.g. "goooood" -> "good")
    text = re.sub(r'(.)\1{2,}', r'\1\1', text)

    # Lowercase
    text = text.lower()

    # Remove special punctuation and digits, keeping letters and spaces
    text = re.sub(r'[^a-z\s]', ' ', text)

    # Collapse multiple whitespace characters into a single space
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def tokenize(text: str) -> List[str]:
    """Splits cleaned text into word tokens."""
    return [word for word in text.split() if word]


def remove_stopwords(tokens: List[str], custom_stopwords: set = None) -> List[str]:
    """
    Removes common stopwords while preserving negation words essential for sentiment.
    """
    sw = custom_stopwords if custom_stopwords is not None else SENTIMENT_STOPWORDS
    return [t for t in tokens if t not in sw]


def simple_stem(word: str) -> str:
    """
    Rule-based suffix stripper (Porter Stemmer simplified baseline).
    Reduces inflectional forms without external binary dependencies.
    """
    if len(word) <= 3:
        return word

    suffixes = [
        ('sses', 'ss'), ('ies', 'i'), ('eed', 'ee'),
        ('ing', ''), ('ed', ''), ('ly', ''),
        ('ment', ''), ('ful', ''), ('ness', ''),
        ('able', ''), ('ible', ''), ('s', '')
    ]

    for suf, rep in suffixes:
        if word.endswith(suf) and len(word) - len(suf) >= 3:
            return word[:-len(suf)] + rep

    return word


def stem_tokens(tokens: List[str]) -> List[str]:
    """Applies stemming to a list of tokens."""
    return [simple_stem(t) for t in tokens]


def preprocess_pipeline(text: str, stem: bool = False) -> str:
    """
    Full text preprocessing pipeline:
    clean -> tokenize -> remove stopwords -> (optional) stem -> join to string.
    """
    cleaned = clean_text(text)
    tokens = tokenize(cleaned)
    filtered = remove_stopwords(tokens)
    if stem:
        filtered = stem_tokens(filtered)
    return " ".join(filtered)
