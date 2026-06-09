import pandas as pd

def rank_candidates(candidate_scores):
    """
    candidate_scores: list of dicts with keys:
      name, score, skills_found, skills_missing
    Returns: sorted DataFrame, best first
    """
    if not candidate_scores:
        df = pd.DataFrame(columns=["name", "score", "skills_found", "skills_missing"])
        df.index.name = 'rank'
        return df
    df = pd.DataFrame(candidate_scores)
    df = df.sort_values(by='score', ascending=False).reset_index(drop=True)
    df.index += 1  # rank starts at 1
    df.index.name = 'rank'
    return df