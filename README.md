# Plagiarism Detector Using String Matching Algorithms

## Project Overview
This project builds a beginner-friendly plagiarism detection pipeline using classic string matching algorithms, fingerprinting, and similarity scoring.

The detector supports:
- Exact match detection using KMP and Rabin–Karp
- Near-duplicate detection using shingling and winnowing fingerprinting
- Similarity estimation using Jaccard and TF-IDF cosine scoring
- A CLI analyzer and a simple FastAPI dashboard

## Problem Statement
A plagiarism detector compares a submitted document against reference sources to identify copied, near-duplicate, or paraphrased content.

It solves these problems:
- exact copy-paste detection
- near-duplicate sentence matching
- similarity scoring for human review
- evidence generation for transparency

## Why It Matters
Colleges, EdTech platforms, publishers, and content teams need plagiarism detection to protect academic integrity, stop unauthorized reuse, and evaluate originality. A layered DSA-based tool is valuable because it explains results and scales better than black-box models.

---

## Tech Stack Options
### Option A: Easy
- Python only
- CLI-based input and file handling
- Basic exact matching with KMP and Rabin–Karp
- Simple similarity scores and text reports

### Option B: Intermediate
- Python modules and reusable functions
- Shingling + winnowing fingerprinting
- Manual TF-IDF cosine similarity
- FastAPI endpoint + static dashboard

### Option C: Advanced
- Add MinHash and LSH candidate generation
- Add sentence embeddings / semantic similarity
- Add a React or Vue frontend dashboard
- Add corpus indexing and batch analysis

**Best choice for students:** Option B. It balances clarity, DSA focus, and real-world value while remaining achievable.

---

## Folder Structure
```
Plagiarism-Detector-String-Matching/
├── documents/          # sample input documents
├── src/                # Python modules
├── outputs/            # generated outputs and analysis examples
├── reports/            # report files from analysis
├── docs/               # project documentation and planning notes
├── README.md
├── requirements.txt
├── .gitignore
├── main.py
├── api.py
└── dashboard.html
```

## Installation Guide
### Python setup
1. Install Python 3.10+ from python.org
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate it:
   - Windows: `source .venv/Scripts/activate`
   - Mac/Linux: `source .venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the CLI
```bash
python main.py --original documents/reference1.txt --submitted documents/submitted.txt --output reports/sample_report.txt
```

### Running the dashboard
```bash
uvicorn api:app --reload --port 8000
```
Open `http://127.0.0.1:8000` in your browser.

---

## How It Works
Workflow:
1. Input documents
2. Text preprocessing
3. Exact matching (KMP / Rabin–Karp)
4. Fingerprint overlap (shingling + winnowing)
5. Similarity calculation (Jaccard / TF-IDF)
6. Final score and evidence report

---

## Sample Output
- Plagiarism score
- Exact coverage percentage
- Fingerprint overlap percentage
- TF-IDF cosine similarity
- Jaccard 4-gram similarity
- Highlighted matched snippets

---

## Learning Outcomes
- Understand KMP and Rabin–Karp string matching
- Build robust text normalization and preprocessing
- Apply shingling and winnowing fingerprints
- Compute similarity scores using TF-IDF and Jaccard
- Design a simple API and UI for a DSA project
- Create GitHub-ready documentation and evidence files

## Additional Documentation
- `docs/PROJECT_PLAN.md` — phase-wise implementation plan
- `docs/INTERVIEW_PREP.md` — interview questions, answers, and talking points
- `reports/sample_report.txt` — example run report output
