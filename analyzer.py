"""The brain: finds skills in text and compares resume vs job description."""
import json, re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = json.loads((Path(__file__).parent / "data" / "skills.json").read_text())

def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower())

def find_skills(text: str) -> set:
    """Return the names of every known skill that appears in the text."""
    text, found = clean(text), set()
    for s in SKILLS:
        for alias in s["aliases"]:
            # whole-word match, so "java" doesn't match "javascript"
            if re.search(r"(?<![a-z0-9+#])" + re.escape(alias) + r"(?![a-z0-9+#])", text):
                found.add(s["name"]); break
    return found

def similarity(a: str, b: str) -> float:
    """TF-IDF + cosine similarity: how alike are the two texts (0-100)?"""
    try:
        m = TfidfVectorizer(stop_words="english").fit_transform([clean(a), clean(b)])
        return round(float(cosine_similarity(m[0], m[1])[0][0]) * 100, 1)
    except ValueError:
        return 0.0

def analyze(resume: str, jd: str) -> dict:
    have, need = find_skills(resume), find_skills(jd)
    matched, missing = sorted(need & have), sorted(need - have)
    by_name = {s["name"]: s for s in SKILLS}
    return {
        "matched": matched,
        "missing": [{"name": n, "category": by_name[n]["category"], "url": by_name[n]["url"]} for n in missing],
        "extra": sorted(have - need),
        "score": round(100 * len(matched) / len(need)) if need else 0,
        "similarity": similarity(resume, jd),
        "jd_skill_count": len(need),
    }
