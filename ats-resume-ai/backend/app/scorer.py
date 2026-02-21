from typing import Dict, List, Tuple


WEIGHTS = {
    "hard_skills": 0.6,
    "tools": 0.25,
    "soft_skills": 0.15,
}


def _category_score(resume_items: List[str], jd_items: List[str]) -> float:
    if not jd_items:
        return 1.0
    resume_set = set(resume_items)
    jd_set = set(jd_items)
    return len(resume_set.intersection(jd_set)) / len(jd_set)


def score_ats(resume_skills: Dict[str, List[str]], jd_skills: Dict[str, List[str]]) -> float:
    """Compute weighted ATS score as a percentage."""
    total = 0.0
    for category, weight in WEIGHTS.items():
        total += _category_score(resume_skills.get(category, []), jd_skills.get(category, [])) * weight
    return round(total * 100, 2)


def matched_and_missing(resume_skills: Dict[str, List[str]], jd_skills: Dict[str, List[str]]) -> Tuple[List[str], List[str]]:
    """Return flattened matched and missing JD skills."""
    matched = []
    missing = []

    for category in WEIGHTS.keys():
        resume_set = set(resume_skills.get(category, []))
        jd_set = set(jd_skills.get(category, []))
        matched.extend(sorted(resume_set.intersection(jd_set)))
        missing.extend(sorted(jd_set - resume_set))

    return sorted(set(matched)), sorted(set(missing))


def build_truthful_suggestions(missing_skills: List[str]) -> List[str]:
    """Generate safe suggestions that do not claim unverified experience."""
    suggestions = []
    for skill in missing_skills:
        suggestions.append(
            f"If you have real experience with '{skill}', add a concise bullet with concrete context and outcomes."
        )
    return suggestions
