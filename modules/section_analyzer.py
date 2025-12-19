import re
from typing import Dict, List

def _clean(text: str) -> str:
    text = (text or "").lower()
    text = re.sub(r"[^a-z0-9+\-\. ]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def _to_text(x) -> str:
    if x is None:
        return ""
    if isinstance(x, str):
        return x
    if isinstance(x, list):
        if len(x) > 0 and isinstance(x[0], dict):
            parts = []
            for d in x:
                if not isinstance(d, dict):
                    parts.append(str(d))
                    continue
                for key in ("title", "name", "company", "degree", "school", "description"):
                    val = d.get(key)
                    if isinstance(val, list):
                        parts.extend([str(v) for v in val])
                    elif val:
                        parts.append(str(val))
            return " ".join(parts)
        else:
            return " ".join([str(v) for v in x])
    if isinstance(x, dict):
        return " ".join([str(v) for v in x.values()])
    return str(x)
def _tokenize(text: str) -> List[str]:
    text = _clean(text)
    tokens = [t for t in text.split() if len(t) > 2]
    stop = {
        'and','or','the','for','with','from','this','that','have','has','are','was','were','into','onto','about','your','you','our','their','his','her','its','also','can','will','able','using','use','based','such','per','via','on','in','to','of','as','by','an','a'
    }
    return [t for t in tokens if t not in stop]

def _bow_cosine(a: str, b: str) -> float:
    ta = _tokenize(a)
    tb = _tokenize(b)
    from collections import Counter
    ca = Counter(ta)
    cb = Counter(tb)
    vocab = set(ca) | set(cb)
    if not vocab:
        return 0.0
    dot = sum(ca[t] * cb[t] for t in vocab)
    import math
    na = math.sqrt(sum(c*c for c in ca.values()))
    nb = math.sqrt(sum(c*c for c in cb.values()))
    return (dot / (na * nb)) if (na and nb) else 0.0

def _highlight(text: str, jd_terms: List[str]) -> str:
    terms = sorted(set(jd_terms), key=len, reverse=True)
    html = _to_text(text) or ""
    for t in terms:
        if not t or len(t) < 3:
            continue
        pattern = re.compile(rf"(?i)\b({re.escape(t)})\b")
        html = pattern.sub(r'<span class="hl-match">\1</span>', html)
    return html

def analyze_sections(profile_data: Dict, jd_terms: Dict[str, List[str]]) -> Dict:
    skills = profile_data.get('skills') or []
    experience = profile_data.get('experience')
    projects = profile_data.get('projects')
    exp_text = _to_text(experience)
    proj_text = _to_text(projects)

    jd_skills = jd_terms.get('required_skills') or []
    jd_exp = jd_terms.get('experience_keywords') or jd_skills
    jd_proj = jd_terms.get('project_keywords') or jd_skills

    skills_set = set([s.lower().strip() for s in skills])
    jd_skills_set = set([s.lower().strip() for s in jd_skills])
    matched_skills = sorted(list(skills_set & jd_skills_set))
    missing_skills = sorted(list(jd_skills_set - skills_set))
    skills_ratio = len(matched_skills) / max(len(jd_skills_set), 1)

    exp_sim = _bow_cosine(_clean(exp_text), _clean(" ".join(jd_exp)))
    proj_sim = _bow_cosine(_clean(proj_text), _clean(" ".join(jd_proj)))
    proj_text_tokens = set(_tokenize(proj_text))
    proj_kw_pool = set([s.lower().strip() for s in (jd_proj + jd_skills)])
    proj_kw_matches = len(proj_kw_pool & proj_text_tokens)
    proj_kw_ratio = proj_kw_matches / max(len(proj_kw_pool), 1)

    all_terms = list(set(jd_skills + jd_exp + jd_proj))
    exp_highlight = _highlight(exp_text, all_terms)
    proj_highlight = _highlight(proj_text, all_terms)

    # Keyword gap from union of JD terms
    resume_tokens = set(_tokenize(" ".join(skills) + " " + exp_text + " " + proj_text))
    jd_tokens = set(_tokenize(" ".join(all_terms)))
    missing_tokens = sorted(list(jd_tokens - resume_tokens))[:50]
    matched_tokens = sorted(list(jd_tokens & resume_tokens))[:50]

    # Points rubric
    proj_score = max(0.0, min(1.0, (0.6 * proj_sim) + (0.4 * proj_kw_ratio)))
    points = {
        "skills": {"obtained": round(skills_ratio * 40), "total": 40},
        "experience": {"obtained": round(exp_sim * 25), "total": 25},
        "projects": {"obtained": round(proj_score * 25), "total": 25},
        "keywords_ats": {"obtained": round(len(matched_tokens) / max(len(jd_tokens),1) * 10), "total": 10},
    }

    return {
        "points": points,
        "similarities": {
            "skills_ratio": round(skills_ratio * 100, 1),
            "experience_cosine": round(exp_sim * 100, 1),
            "projects_cosine": round(proj_sim * 100, 1),
        },
        "highlights": {
            "experience_html": exp_highlight,
            "projects_html": proj_highlight,
        },
        "keywords": {
            "matched": matched_tokens,
            "missing": missing_tokens,
        },
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
    }
