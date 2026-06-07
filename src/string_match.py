from typing import List, Tuple, Set


def build_lps(pattern: str) -> List[int]:
    """Compute the longest prefix suffix table for KMP."""
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    """Return all start indices where pattern appears in text using KMP."""
    if not pattern or not text or len(pattern) > len(text):
        return []
    lps = build_lps(pattern)
    result = []
    i = 0
    j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                result.append(i - j)
                j = lps[j - 1]
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return result


def rabin_karp_search(text: str, pattern: str, base: int = 256, mod: int = 10 ** 9 + 7) -> List[int]:
    """Return starting indices of pattern in text using Rabin-Karp hash matching."""
    if not pattern or not text or len(pattern) > len(text):
        return []
    n = len(text)
    m = len(pattern)
    target_hash = 0
    window_hash = 0
    power = 1
    for i in range(m - 1):
        power = (power * base) % mod
    for i in range(m):
        target_hash = (target_hash * base + ord(pattern[i])) % mod
        window_hash = (window_hash * base + ord(text[i])) % mod
    results = []
    for i in range(n - m + 1):
        if window_hash == target_hash and text[i : i + m] == pattern:
            results.append(i)
        if i < n - m:
            window_hash = (window_hash - ord(text[i]) * power) % mod
            window_hash = (window_hash * base + ord(text[i + m])) % mod
            window_hash = (window_hash + mod) % mod
    return results


def find_rabin_karp_phrases(submission: str, reference: str, window: int = 40) -> Set[Tuple[int, int]]:
    """Return a set of exact matching phrase positions between submission and reference."""
    matches = set()
    if len(submission) < window or len(reference) < window:
        return matches
    ref_hashes = {}
    base = 256
    mod = 10 ** 9 + 7
    power = pow(base, window - 1, mod)
    ref_hash = 0
    for i in range(window):
        ref_hash = (ref_hash * base + ord(reference[i])) % mod
    ref_hashes.setdefault(ref_hash, []).append(0)
    for i in range(window, len(reference)):
        ref_hash = (ref_hash - ord(reference[i - window]) * power) % mod
        ref_hash = (ref_hash * base + ord(reference[i])) % mod
        ref_hash = (ref_hash + mod) % mod
        ref_hashes.setdefault(ref_hash, []).append(i - window + 1)
    sub_hash = 0
    for i in range(window):
        sub_hash = (sub_hash * base + ord(submission[i])) % mod
    if sub_hash in ref_hashes:
        for ref_pos in ref_hashes[sub_hash]:
            if submission[:window] == reference[ref_pos : ref_pos + window]:
                matches.add((0, ref_pos))
    for i in range(window, len(submission)):
        sub_hash = (sub_hash - ord(submission[i - window]) * power) % mod
        sub_hash = (sub_hash * base + ord(submission[i])) % mod
        sub_hash = (sub_hash + mod) % mod
        if sub_hash in ref_hashes:
            sub_start = i - window + 1
            for ref_start in ref_hashes[sub_hash]:
                if submission[sub_start : sub_start + window] == reference[ref_start : ref_start + window]:
                    matches.add((sub_start, ref_start))
    return matches


def merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """Merge overlapping intervals given as (start, end)."""
    if not intervals:
        return []
    sorted_intervals = sorted(intervals, key=lambda item: item[0])
    merged = [sorted_intervals[0]]
    for current_start, current_end in sorted_intervals[1:]:
        last_start, last_end = merged[-1]
        if current_start <= last_end:
            merged[-1] = (last_start, max(last_end, current_end))
        else:
            merged.append((current_start, current_end))
    return merged


def coverage_ratio(intervals: List[Tuple[int, int]], length: int) -> float:
    """Return fraction of length covered by the given intervals."""
    if length <= 0:
        return 0.0
    merged = merge_intervals(intervals)
    covered = sum(end - start for start, end in merged)
    return covered / length
