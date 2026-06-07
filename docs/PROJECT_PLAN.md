# Project Plan: Plagiarism Detector Using String Matching Algorithms

## Phase 1: Setup
- Create the repository structure
- Add Python modules and README
- Verify project runs locally
- Expected output: CLI help message
- Common mistake: forgetting to activate the virtual environment

## Phase 2: Document input creation
- Add sample reference and submission text files
- Ensure consistent `.txt` encoding
- Expected output: readable sample documents
- Common mistake: mixing file paths or not using UTF-8

## Phase 3: File reading
- Implement `read_text_file` and folder loader
- Expected output: strings loaded from disk
- Common mistake: reading binary or wrong newline handling

## Phase 4: Text preprocessing
- Normalize whitespace, punctuation, case
- Tokenize words and split sentences
- Expected output: normalized text strings for comparison
- Common mistake: leaving punctuation that blocks exact match

## Phase 5: Naive string matching
- Implement exact sentence matching with KMP
- Expected output: exact match positions
- Common mistake: using raw text instead of normalized text

## Phase 6: KMP algorithm implementation
- Build LPS array and search function
- Expected output: all exact match start indices
- Common mistake: incorrect prefix table values

## Phase 7: Rabin-Karp implementation
- Add rolling-window phrase search
- Expected output: fast exact window matches
- Common mistake: hash collisions without verification

## Phase 8: Similarity score calculation
- Add fingerprint overlap, Jaccard, TF-IDF
- Expected output: numerical similarity metrics
- Common mistake: dividing by zero when one text is empty

## Phase 9: Matched content report generation
- Write summary report text and matched snippets
- Expected output: human-readable report file
- Common mistake: not merging overlapping span intervals

## Phase 10: GitHub upload
- Commit code, README, sample files
- Push repo to GitHub with a meaningful description
- Expected output: repository URL and project history
- Common mistake: committing virtual environment or output artifacts
