# Resume & Job Match Agent

A Streamlit portfolio prototype that parses a PDF resume, compares its text with a small job-listing dataset, ranks roles using TF-IDF cosine similarity, and asks an LLM for skill/keyword suggestions.

> **Demo limitation:** The current job fetcher uses a hard-coded sample dataset. It does not retrieve live vacancies. Similarity values are text-similarity scores—not ATS scores, hiring probabilities, or guarantees of interview suitability.

## Features

- Upload a resume in PDF format.
- Extract selectable PDF text using `pdfplumber`.
- Filter sample job records by role and location.
- Rank job descriptions against the resume using TF-IDF and cosine similarity.
- Display role, company, location, sample description, and similarity score.
- Generate resume keyword suggestions from the top matching descriptions using an OpenAI chat model.

## How it works

```text
PDF resume
    |
    v
pdfplumber text extraction
    |
    v
Role + location input
    |
    v
Sample job dataset (job_fetcher.py)
    |
    v
TF-IDF vectorization
    |
    v
Cosine similarity ranking
    |
    v
Top matches + LLM keyword suggestions
```

## Technology

- Python
- Streamlit
- pdfplumber
- scikit-learn (TF-IDF, cosine similarity)
- OpenAI Python SDK

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/nithish1923/resume_job_matcher.git
cd resume_job_matcher
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the OpenAI API key

For local Streamlit development, add a file at `.streamlit/secrets.toml`:

```toml
OPENAI_API_KEY = "your-api-key"
```

Keep this file out of version control. In a deployed Streamlit app, add `OPENAI_API_KEY` through the app's Secrets settings. Do not commit credentials.

### 5. Launch

```bash
streamlit run app.py
```

Upload a text-based PDF resume, enter a target role and location, and review the ranked sample results.

## Project structure

```text
.
├── app.py
├── resume_parser.py
├── job_fetcher.py
├── job_matcher.py
├── keyword_enhancer.py
└── requirements.txt
```

## Current limitations and next engineering steps

- **Sample listings only:** Replace the hard-coded records in `job_fetcher.py` with an authorized jobs API or curated source, respecting its terms and rate limits.
- **Fallback behavior:** When no role/location match is found, the current fetcher returns sample records. Treat these as examples, not actual matches.
- **Text-based PDFs:** Scanned resumes need an OCR path.
- **Similarity is not qualification:** TF-IDF does not understand seniority, transferable skills, eligibility, or context. Validate rankings with representative test cases.
- **Keyword suggestions:** LLM suggestions may be inaccurate. Never add skills or experience to a resume unless they genuinely reflect the candidate.
- **Privacy:** Resume files contain personal information. Define retention, access, and deletion controls before deploying for multiple users.

## License

No license file is currently included. Add a license before redistributing or reusing this project.
