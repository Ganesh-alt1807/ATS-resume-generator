import json
import re
from pathlib import Path
from typing import Dict, List


def load_skills_taxonomy(skills_path: str | None = None) -> Dict[str, List[str]]:
    """Load skills taxonomy JSON from disk."""
    if skills_path:
        path = Path(skills_path)
    else:
        path = Path(__file__).resolve().parents[2] / "skills.json"

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "hard_skills": sorted(set(s.lower().strip() for s in data.get("hard_skills", []) if s.strip())),
        "tools": sorted(set(s.lower().strip() for s in data.get("tools", []) if s.strip())),
        "soft_skills": sorted(set(s.lower().strip() for s in data.get("soft_skills", []) if s.strip())),
    }


def extract_skills(text: str, skills_list: List[str]) -> List[str]:
    """Case-insensitive exact/phrase matching of skills in text."""
    if not text:
        return []

    source = text.lower()
    found = []
    for skill in skills_list:
        pattern = rf"(?<!\w){re.escape(skill.lower())}(?!\w)"
        if re.search(pattern, source):
            found.append(skill)
    return sorted(set(found))


def extract_skills_by_category(text: str, taxonomy: Dict[str, List[str]]) -> Dict[str, List[str]]:
    """Extract matched skills for each category from text."""
    return {
        "hard_skills": extract_skills(text, taxonomy.get("hard_skills", [])),
        "tools": extract_skills(text, taxonomy.get("tools", [])),
        "soft_skills": extract_skills(text, taxonomy.get("soft_skills", [])),
    }
