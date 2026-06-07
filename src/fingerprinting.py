import hashlib
from collections import deque
from typing import List, Tuple, Set


def shingle_tokens(text: str, k: int = 5) -> List[Tuple[int, str]]:
    """Return a list of k-word shingles with start token positions."""
    tokens = [token for token in text.split() if token]
    return [(i, " ".join(tokens[i : i + k])) for i in range(len(tokens) - k + 1)]


def hash_shingle(shingle: str) -> int:
    """Create a stable hash for a shingle string."""
    return int(hashlib.sha256(shingle.encode("utf-8")).hexdigest()[:16], 16)


def winnow_fingerprints(text: str, k: int = 5, t: int = 9) -> Set[int]:
    """Return a set of winnowed fingerprints for the given normalized text."""
    shingles = shingle_tokens(text, k)
    if not shingles:
        return set()
    window_size = max(1, t - k + 1)
    fingerprint_set = set()
    deque_window = deque()
    for i, item in enumerate(shingles):
        deque_window.append(item)
        if len(deque_window) < window_size:
            continue
        if len(deque_window) > window_size:
            deque_window.popleft()
        min_hash = min((hash_shingle(sh) for _, sh in deque_window))
        fingerprint_set.add(min_hash)
    return fingerprint_set


def fingerprint_overlap(submission: str, reference: str, k: int = 5, t: int = 9) -> float:
    """Return shared fingerprint overlap between submission and reference."""
    sub_fps = winnow_fingerprints(submission, k=k, t=t)
    ref_fps = winnow_fingerprints(reference, k=k, t=t)
    if not sub_fps:
        return 0.0
    overlap = len(sub_fps.intersection(ref_fps))
    return overlap / len(sub_fps)
