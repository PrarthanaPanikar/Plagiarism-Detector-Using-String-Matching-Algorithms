import os
import re
import unicodedata
from typing import List, Tuple, Dict


def read_text_file(path: str) -> str:
    """Read plain text from a file and return the content."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def normalize_text(text: str) -> Tuple[str, List[int]]:
    """Normalize text for matching and return a normalized string plus index map."""
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.lower()
    tokens = []
    original_indices = []
    for index, char in enumerate(text):
        if char.isalnum() or char.isspace():
            tokens.append(char)
            original_indices.append(index)
        elif char in ".,;:!?" and char.isspace() is False:
            tokens.append(" ")
            original_indices.append(index)
    normalized = re.sub(r"\s+", " ", "".join(tokens)).strip()
    return normalized, original_indices


def split_sentences(text: str) -> List[str]:
    """Split text into sentence-like pieces for exact matching."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    sentences = [p.strip() for p in parts if p.strip()]
    return sentences


def tokenize_words(text: str) -> List[str]:
    """Return word tokens for a normalized text string."""
    return [token for token in text.split() if token]


def load_documents(folder: str) -> Dict[str, str]:
    """Load all text files from a local folder and return id-to-text mapping."""
    docs = {}
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if os.path.isfile(path) and name.lower().endswith(".txt"):
            docs[name] = read_text_file(path)
    return docs
