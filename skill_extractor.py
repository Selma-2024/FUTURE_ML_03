import spacy
import sys
import subprocess

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("[INFO] Downloading spaCy model 'en_core_web_sm'...")
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

# A starter skill set — extend this list for your job role
TECH_SKILLS = {
    "python", "java", "sql", "machine learning", "deep learning",
    "tensorflow", "pytorch", "scikit-learn", "nlp", "natural language processing",
    "data analysis", "pandas", "numpy", "excel", "tableau", "power bi",
    "aws", "azure", "docker", "git", "javascript", "react", "node.js",
    "statistics", "communication", "leadership", "teamwork", "agile"
}

def extract_skills(text):
    """Return set of skills found in the given text."""
    text_lower = text.lower()
    found = set()

    # Direct keyword match
    for skill in TECH_SKILLS:
        if skill in text_lower:
            found.add(skill)

    # spaCy noun chunks (catches multi-word skills)
    doc = nlp(text_lower)
    for chunk in doc.noun_chunks:
        chunk_text = chunk.text.strip()
        if chunk_text in TECH_SKILLS:
            found.add(chunk_text)

    return found

def get_skill_gap(resume_skills, jd_skills):
    """Skills required by JD but missing in resume."""
    return jd_skills - resume_skills