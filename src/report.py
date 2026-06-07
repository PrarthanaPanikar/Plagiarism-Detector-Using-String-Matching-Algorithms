from typing import Dict, List, Tuple


def merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda item: item[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        last_start, last_end = merged[-1]
        if start <= last_end:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged


def extract_snippets(text: str, intervals: List[Tuple[int, int]], window: int = 30) -> List[str]:
    snippets = []
    for start, end in merge_intervals(intervals):
        before = max(0, start - window)
        after = min(len(text), end + window)
        snippet = text[before:after].replace("\n", " ")
        snippets.append(snippet.strip())
    return snippets


def build_report(
    file_a: str,
    file_b: str,
    results: Dict,
    snippets: List[str],
) -> str:
    lines = [
        f"Plagiarism Detection Report",
        f"===========================",
        f"Original file: {file_a}",
        f"Submitted file: {file_b}",
        "",
        f"Overall plagiarism score: {results['score']} / 100",
        f"Exact coverage: {results['exact_coverage']:.2%}",
        f"Fingerprint overlap: {results['fingerprint_overlap']:.2%}",
        f"TF-IDF cosine: {results['tfidf']:.2f}",
        f"Jaccard 4-gram: {results['jaccard']:.2f}",
        "",
        "Matched evidence snippets:",
    ]
    if snippets:
        for i, snippet in enumerate(snippets, start=1):
            lines.append(f"{i}. {snippet}")
    else:
        lines.append("No exact match snippets found.")
    return "\n".join(lines)
