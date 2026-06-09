# Resume Screener — Candidate Ranking & Skill Gap Analyzer

This repository contains the implementation of a **Resume Screener**, completed as **Task 3 (Final Task)** of the **Future Interns** internship program.

The project evaluates candidate resumes against a job description using Natural Language Processing (NLP) and vector similarity. It automatically parses a dataset of resumes, extracts key skills, computes similarity scores, ranks candidate matches, and generates visual analytics.

---

## Key Features
- **Semantic Text Cleaning:** Preprocesses raw resumes and job descriptions by normalizing text, removing stop words, and filtering noise.
- **Skill Extraction:** Uses `spaCy` to extract job-specific technical and soft skills from candidates' resumes and identifies any missing skills based on the job description.
- **TF-IDF & Cosine Similarity Scoring:** Computes the mathematical similarity between resumes and the job description.
- **Automated Sample Extraction:** Automatically parses the `Resume.csv` dataset and populates the screening queue with diverse candidate resumes.
- **Visual Analytics:** Generates a horizontal bar chart showing candidate similarity rankings with a configurable shortlisting threshold line.
- **Output Export:** Automatically outputs screening results to a structured CSV file for HR use.

---

## Repository Structure
```text
├── data/
│   ├── Resume/
│   │   ├── Resume.csv              # Full dataset containing candidates' resumes
│   │   └── job_description.txt     # Target job description file
│   └── resumes/                    # Extracted sample resumes used during screening (auto-generated)
├── src/
│   ├── preprocess.py               # Tokenization and text cleaning logic
│   ├── skill_extractor.py          # spaCy-based skill matching and gap analysis
│   ├── scorer.py                   # Cosine similarity and TF-IDF scoring module
│   └── ranker.py                   # Candidate sorting and DataFrame formatting
├── output/                         # Directory where outputs are saved
│   ├── results.csv                 # Detailed candidate score report
│   └── ranking_chart.png           # Visual breakdown of applicant scores
├── requirements.txt                # Required library dependencies
├── main.py                         # Main execution pipeline entry point
└── README.md                       # Documentation
```

---

## Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/your-username/resume-screener.git
   cd resume-screener
   ```

2. **Set Up a Virtual Environment:**
   ```bash
   python -m venv venv
   # Activate on Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # Activate on Linux/macOS:
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run

Execute the main pipeline using the active environment python interpreter:
```bash
python main.py
```

### What Happens Behind the Scenes:
1. **Model & Corpora Setup:** The script downloads NLTK packages (`punkt`, `stopwords`) and installs the `spaCy en_core_web_sm` model automatically if not already present.
2. **Setup Verification:** If `data/resumes` is empty, it automatically reads the main `Resume.csv` and extracts sample applicant resumes representing distinct categories.
3. **Screening Pipeline:** It scores and extracts skills for each resume.
4. **Export & Visuals:** Candidate ranks are printed in the terminal, written to `output/results.csv`, and plotted in `output/ranking_chart.png`.

---

## Acknowledgment
This project was built as part of the **Future Interns** Internship Program. Special thanks to the Future Interns team for providing this learning opportunity.
