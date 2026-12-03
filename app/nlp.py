import re

SKILL_PATTERNS: dict[str, str] = {
    "python": r"\bpython\b",
    "typescript": r"\btypescript\b",
    "javascript": r"\bjavascript\b",
    "react": r"\breact(?:\.js)?\b",
    "nextjs": r"\bnext(?:\.?js)?\b",
    "streamlit": r"\bstreamlit\b",
    "fastapi": r"\bfastapi\b",
    "node": r"\bnode(?:\.?js)?\b",
    "nestjs": r"\bnest(?:\.?js)?\b",
    "sql": r"\bsql\b",
    "postgresql": r"\bpostgres(?:ql)?\b",
    "sqlite": r"\bsqlite\b",
    "redis": r"\bredis\b",
    "docker": r"\bdocker\b",
    "kubernetes": r"\bkubernetes|k8s\b",
    "aws": r"\baws|amazon web services\b",
    "gcp": r"\bgcp|google cloud\b",
    "azure": r"\bazure\b",
    "git": r"\bgit\b",
    "rest": r"\brest(?:ful)?\b",
    "graphql": r"\bgraphql\b",
    "dsa": r"\bdata structures|algorithms\b",
    "ml": r"\bmachine learning|\bml\b|\bnlp\b",
}


def extract_jd_skills(jd_text: str, user_skills: list[str] | None = None) -> dict:
    text = (jd_text or "").lower()
    matched = sorted(
        skill
        for skill, pattern in SKILL_PATTERNS.items()
        if re.search(pattern, text, flags=re.IGNORECASE)
    )

    user_set = {s.strip().lower() for s in (user_skills or []) if s.strip()}
    matched_user = [s for s in matched if s in user_set]
    missing_skills = [s for s in matched if s not in user_set]

    match_score = (
        round((len(matched_user) / len(matched)) * 100) if matched else 100
    )

    return {
        "skills": matched,
        "matched_skills": matched_user,
        "missing_skills": missing_skills,
        "match_score": match_score,
    }