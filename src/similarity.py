import math
from collections import Counter
from typing import Dict, List, Set


def ngram_set(text: str, n: int = 4) -> Set[str]:
    """Return a set of word n-grams from normalized text."""
    tokens = [token for token in text.split() if token]
    if len(tokens) < n:
        return set()
    return {" ".join(tokens[i : i + n]) for i in range(len(tokens) - n + 1)}


def jaccard_similarity(set_a: Set[str], set_b: Set[str]) -> float:
    """Compute Jaccard similarity between two sets."""
    if not set_a or not set_b:
        return 0.0
    intersection = len(set_a & set_b)
    union = len(set_a | set_b)
    return intersection / union if union else 0.0


def _term_frequency(tokens: List[str]) -> Dict[str, float]:
    counts = Counter(tokens)
    total = len(tokens)
    return {term: count / total for term, count in counts.items()} if total else {}


def _inverse_document_frequency(documents: List[List[str]]) -> Dict[str, float]:
    df = Counter()
    for tokens in documents:
        df.update(set(tokens))
    total = len(documents)
    return {term: math.log((total + 1) / (1 + freq)) + 1 for term, freq in df.items()}


def tfidf_cosine_similarity(text_a: str, text_b: str) -> float:
    """Compute cosine similarity of TF-IDF vectors for two normalized texts."""
    tokens_a = [token for token in text_a.split() if token]
    tokens_b = [token for token in text_b.split() if token]
    if not tokens_a or not tokens_b:
        return 0.0
    tf_a = _term_frequency(tokens_a)
    tf_b = _term_frequency(tokens_b)
    idf = _inverse_document_frequency([tokens_a, tokens_b])
    vec_a = {term: tf_a.get(term, 0.0) * idf.get(term, 0.0) for term in set(tf_a) | set(tf_b)}
    vec_b = {term: tf_b.get(term, 0.0) * idf.get(term, 0.0) for term in set(tf_a) | set(tf_b)}
    dot_product = sum(vec_a[term] * vec_b[term] for term in vec_a)
    norm_a = math.sqrt(sum(value * value for value in vec_a.values()))
    norm_b = math.sqrt(sum(value * value for value in vec_b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)
