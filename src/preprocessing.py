# src/preprocessing.py
import re
from typing import List
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

STOPWORDS = set(stopwords.words("english"))

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = text.lower()
    # hapus karakter non-huruf
    text = re.sub(r"[^a-z\s]", " ", text)
    # hapus spasi berlebih
    text = re.sub(r"\s+", " ", text).strip()
    return text

def tokenize(text: str) -> List[str]:
    tokens = word_tokenize(text)
    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 2]
    return tokens

def preprocess(text: str) -> List[str]:
    return tokenize(clean_text(text))
