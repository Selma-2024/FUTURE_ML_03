import os
import pandas as pd
import matplotlib.pyplot as plt
from src.preprocess import clean_text
from src.skill_extractor import extract_skills, get_skill_gap
from src.scorer import compute_similarity
from src.ranker import rank_candidates

# ── 1. Load job description ─────────────────────────────────────────────────
jd_path = "data/job_description.txt"
if not os.path.exists(jd_path):
    fallback_jd = "data/Resume/job_description.txt"
    if os.path.exists(fallback_jd):
        import shutil
        os.makedirs(os.path.dirname(jd_path) or ".", exist_ok=True)
        shutil.copy(fallback_jd, jd_path)
        print(f"[SUCCESS] Copied job description from '{fallback_jd}' to '{jd_path}'")
    else:
        os.makedirs(os.path.dirname(jd_path) or ".", exist_ok=True)
        with open(jd_path, "w", encoding="utf-8") as f:
            f.write("We are looking for a Data Science Intern with experience in Python, machine learning, and data analysis.")
        print(f"[INFO] Created default job description at '{jd_path}'")

with open(jd_path, "r", encoding="utf-8") as f:
    raw_jd = f.read()

jd_clean = clean_text(raw_jd)
jd_skills = extract_skills(raw_jd)
print(f"[SUCCESS] JD loaded. Skills required: {jd_skills}\n")

# ── 2. Load resumes from data/resumes/ folder ────────────────────────────────
resume_dir = "data/resumes"
if not os.path.exists(resume_dir) or not any(f.endswith('.txt') for f in os.listdir(resume_dir)):
    print("[INFO] 'data/resumes' folder is empty or doesn't exist.")
    csv_path = "data/Resume/Resume.csv"
    if os.path.exists(csv_path):
        print(f"[INFO] Found '{csv_path}'. Extracting sample resumes...")
        os.makedirs(resume_dir, exist_ok=True)
        try:
            df_csv = pd.read_csv(csv_path, nrows=100)  # Read first 100 rows to find a mix
            sample_df = df_csv.drop_duplicates(subset=['Category']).head(12)
            if len(sample_df) < 5:
                sample_df = df_csv.head(12)
            for idx, row in sample_df.iterrows():
                cat = str(row['Category']).replace('/', '_').replace(' ', '_')
                res_id = row['ID']
                res_text = row['Resume_str']
                filename = f"{cat}_{res_id}.txt"
                with open(os.path.join(resume_dir, filename), "w", encoding="utf-8") as f:
                    f.write(str(res_text))
            print(f"[SUCCESS] Extracted {len(sample_df)} sample resumes to '{resume_dir}'.\n")
        except Exception as e:
            print(f"[ERROR] Error reading CSV or extracting resumes: {e}\n")
    else:
        print(f"[WARNING] Could not find '{csv_path}' to extract sample resumes. Creating fallback resume files...")
        os.makedirs(resume_dir, exist_ok=True)
        fallback_res = os.path.join(resume_dir, "sample_candidate.txt")
        with open(fallback_res, "w", encoding="utf-8") as f:
            f.write("Jane Doe\nSkills: python, sql, pandas, machine learning, data analysis")
        print(f"[SUCCESS] Created fallback resume file at '{fallback_res}'\n")

results = []
if os.path.exists(resume_dir):
    for filename in os.listdir(resume_dir):
        if not filename.endswith(".txt"):
            continue

        path = os.path.join(resume_dir, filename)
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            raw_resume = f.read()

        resume_clean = clean_text(raw_resume)
        score = compute_similarity(resume_clean, jd_clean)
        resume_skills = extract_skills(raw_resume)
        missing = get_skill_gap(resume_skills, jd_skills)

        results.append({
            "name": filename.replace(".txt", ""),
            "score": score,
            "skills_found": ", ".join(sorted(resume_skills)) or "None detected",
            "skills_missing": ", ".join(sorted(missing)) or "None — great match!"
        })

# ── 3. Rank and display ──────────────────────────────────────────────────────
ranked_df = rank_candidates(results)

print("=" * 60)
print("           CANDIDATE RANKING RESULTS")
print("=" * 60)
if not ranked_df.empty:
    for i, row in ranked_df.iterrows():
        print(f"\nRank #{i}  {row['name']}")
        print(f"  Score:          {row['score']:.2%}")
        print(f"  Skills found:   {row['skills_found']}")
        print(f"  Skills missing: {row['skills_missing']}")
else:
    print("\n[WARNING] No candidates found to rank.\n")

# ── 4. Save to CSV ───────────────────────────────────────────────────────────
os.makedirs("output", exist_ok=True)
ranked_df.to_csv("output/results.csv")
print("\n[SUCCESS] Results saved to output/results.csv")

# ── 5. Bar chart ─────────────────────────────────────────────────────────────
if not ranked_df.empty:
    plt.figure(figsize=(10, 5))
    colors = ['#2E86AB' if s >= 0.5 else '#A8DADC' for s in ranked_df['score']]
    plt.barh(ranked_df['name'], ranked_df['score'], color=colors)
    plt.xlabel('Similarity Score (0–1)')
    plt.title('Resume Screening Results — Candidate Rankings')
    plt.axvline(x=0.5, color='red', linestyle='--', label='Shortlist threshold (0.5)')
    plt.legend()
    plt.tight_layout()
    plt.savefig("output/ranking_chart.png", dpi=150)
    plt.show()
    print("[SUCCESS] Chart saved to output/ranking_chart.png")
else:
    print("[WARNING] No candidates ranked, chart not generated.")