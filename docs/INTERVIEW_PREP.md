# Interview Preparation: Plagiarism Detector Project

## Key question: Explain your project.
Answer: "I built a plagiarism detection system using classic DSA techniques. It reads text files, normalizes the text, then detects exact copied sentences with KMP and Rabin–Karp. It also identifies near-duplicate content using shingling and winnowing fingerprints, and it scores semantic similarity using Jaccard 4-grams and TF-IDF cosine similarity. The tool has both a CLI and a small FastAPI dashboard."

## Technical Questions
1. What is the KMP algorithm and why is it useful here?
   - KMP precomputes a longest-prefix-suffix table to skip redundant comparisons while searching a pattern in text. It is useful for exact sentence matching because it ensures linear time search in the document.

2. How does Rabin–Karp differ from KMP?
   - Rabin–Karp uses rolling hashes to compare windows of text quickly. It is good for sliding-window phrase search and can detect repeated substrings efficiently.

3. What is shingling and why is it important for plagiarism detection?
   - Shingling splits text into overlapping k-word sequences. It makes the detector robust to small edits, because similar sentences share many shingles even if the wording changes.

4. How does winnowing work?
   - Winnowing chooses a subset of shingle hashes by selecting minimum hashes in sliding windows. It reduces noisy matches while preserving evidence of near-duplicate overlap.

5. Why use TF-IDF and Jaccard together?
   - Jaccard measures set overlap of n-grams, which is useful for phrase-level similarity. TF-IDF cosine measures weighted term similarity, which helps compare overall vocabulary and phrase importance.

6. How do you compute TF-IDF without external libraries?
   - By counting term frequencies in each document, computing inverse document frequency across the corpus, and using cosine similarity between weighted vectors.

7. What data structures are central to this project?
   - Lists for token sequences, dictionaries for frequency counts, sets for unique shingles, and arrays for KMP tables.

8. What is the workflow from text input to report?
   - Input documents -> normalize text -> exact match search -> fingerprint overlap -> similarity scoring -> score aggregation -> report generation.

9. How would you extend this tool for a larger corpus?
   - Add MinHash/LSH for candidate generation, store fingerprint indices in a database, and use batch processing for multiple references.

10. What would you change to support code plagiarism?
   - Tokenize code with syntax-aware parsers, remove comments and whitespace, build token shingles, and apply winnowing to token streams.

## HR / Soft Skills Answers
- "I chose this project because it combines algorithmic thinking with a practical academic integrity problem."
- "It shows that I can design pipelines, write modular Python code, and explain model-free algorithmic decisions."
- "I used GitHub to track work, write a clean README, and produce sample reports as proof of progress."
