import argparse
import os
from src.text_utils import read_text_file, normalize_text, load_documents, split_sentences
from src.string_match import kmp_search, rabin_karp_search, merge_intervals, coverage_ratio
from src.fingerprinting import fingerprint_overlap
from src.similarity import jaccard_similarity, ngram_set, tfidf_cosine_similarity
from src.report import build_report, extract_snippets


def exact_sentence_matches(original_sub_text: str, ref_norm: str, min_length: int = 40):
    sentences = split_sentences(original_sub_text)
    exact_sentences = []
    for sentence in sentences:
        normalized_sentence, _ = normalize_text(sentence)
        if len(normalized_sentence) < min_length:
            continue
        starts = kmp_search(ref_norm, normalized_sentence)
        if starts:
            exact_sentences.append(sentence.strip())
    return exact_sentences


def rabin_karp_windows(sub_norm: str, ref_norm: str, window: int = 40):
    matches = []
    if len(sub_norm) < window or len(ref_norm) < window:
        return matches
    sub_positions = set()
    ref_positions = set()
    # Search for windows in the submission that appear in reference.
    for i in range(len(sub_norm) - window + 1):
        pattern = sub_norm[i : i + window]
        starts = rabin_karp_search(ref_norm, pattern)
        for start in starts:
            sub_positions.add((i, i + window))
            ref_positions.add((start, start + window))
    return merge_intervals(list(sub_positions))


def best_similarity(reference_text: str, submission_text: str, submission_original_text: str = None):
    if submission_original_text is None:
        submission_original_text = submission_text
    exact_sentences = exact_sentence_matches(submission_original_text, reference_text)
    exact_length = sum(len(normalize_text(sentence)[0]) for sentence in exact_sentences)
    exact_coverage = exact_length / len(submission_text) if submission_text else 0.0
    fingerprint_score = fingerprint_overlap(submission_text, reference_text, k=5, t=9)
    jaccard_score = jaccard_similarity(ngram_set(submission_text, n=4), ngram_set(reference_text, n=4))
    tfidf_score = tfidf_cosine_similarity(submission_text, reference_text)
    weighted_score = int(
        100
        * (
            0.4 * exact_coverage
            + 0.3 * fingerprint_score
            + 0.2 * tfidf_score
            + 0.1 * jaccard_score
        )
    )
    return {
        "exact_sentences": exact_sentences,
        "exact_coverage": exact_coverage,
        "fingerprint_overlap": fingerprint_score,
        "jaccard": jaccard_score,
        "tfidf": tfidf_score,
        "score": weighted_score,
    }


def analyze_documents(original_path: str, submitted_path: str, output_path: str = None):
    original_text = read_text_file(original_path)
    submitted_text = read_text_file(submitted_path)
    original_norm, _ = normalize_text(original_text)
    submitted_norm, _ = normalize_text(submitted_text)
    result = best_similarity(original_norm, submitted_norm, submission_original_text=submitted_text)
    snippets = result["exact_sentences"]
    report_text = build_report(original_path, submitted_path, result, snippets)
    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(report_text)
    return report_text


def analyze_folder(original_folder: str, submitted_path: str, output_path: str = None):
    submitted_text = read_text_file(submitted_path)
    submitted_norm, _ = normalize_text(submitted_text)
    references = load_documents(original_folder)
    best = None
    best_name = None
    for name, text in references.items():
        ref_norm, _ = normalize_text(text)
        result = best_similarity(ref_norm, submitted_norm, submission_original_text=submitted_text)
        if best is None or result["score"] > best["score"]:
            best = result
            best_name = name
    if best is None:
        raise ValueError("No reference documents found in folder.")
    snippets = best["exact_sentences"]
    report_text = build_report(best_name, submitted_path, best, snippets)
    if output_path:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(report_text)
    return report_text


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Plagiarism Detector Using String Matching Algorithms"
    )
    parser.add_argument("--original", help="Path to the original/reference document")
    parser.add_argument("--submitted", required=True, help="Path to the submitted document")
    parser.add_argument(
        "--reference-folder",
        help="Optional folder of reference documents to compare against",
    )
    parser.add_argument(
        "--output",
        default="reports/plagiarism_report.txt",
        help="Output report file path",
    )
    args = parser.parse_args()
    if args.reference_folder:
        report_text = analyze_folder(args.reference_folder, args.submitted, args.output)
    elif args.original:
        report_text = analyze_documents(args.original, args.submitted, args.output)
    else:
        parser.error("Either --original or --reference-folder must be provided.")
    print(report_text)


if __name__ == "__main__":
    main()
