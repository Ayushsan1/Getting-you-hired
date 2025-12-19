import os
from dotenv import load_dotenv, find_dotenv
try:
    from openai import OpenAI
except ModuleNotFoundError:
    raise RuntimeError(
        "The 'openai' package is not installed. "
        "Please install it with: pip install openai"
    )
import re
from collections import Counter
import math

class AIService:
    def __init__(self):
        load_dotenv(find_dotenv(), override=False)
        api_key = os.getenv('OPENROUTER_API_KEY')
        # Initialize client only if API key exists; otherwise enable graceful fallback
        if api_key:
            self.client = OpenAI(
                api_key=api_key,
                base_url="https://openrouter.ai/api/v1",
            )
        else:
            self.client = None
        self.model = 'deepseek/deepseek-chat'

    def _tokenize(self, text: str) -> list:
        text = (text or "").lower()
        text = re.sub(r"[^a-z0-9+\-\. ]", " ", text)
        tokens = [t for t in text.split() if len(t) > 2]
        stop = {
            'and','or','the','for','with','from','this','that','have','has','are','was','were','into','onto','about','your','you','our','their','his','her','its','also','can','will','able','using','use','based','such','per','via','on','in','to','of','as','by','an','a'
        }
        return [t for t in tokens if t not in stop]

    def compute_similarity(self, profile_text: str, jd_text: str):
        prof_tokens = self._tokenize(profile_text)
        jd_tokens = self._tokenize(jd_text)
        prof_counts = Counter(prof_tokens)
        jd_counts = Counter(jd_tokens)
        vocab = set(prof_counts) | set(jd_counts)
        if not vocab:
            score_pct = 0.0
        else:
            dot = sum(prof_counts[t] * jd_counts[t] for t in vocab)
            prof_norm = math.sqrt(sum(c*c for c in prof_counts.values()))
            jd_norm = math.sqrt(sum(c*c for c in jd_counts.values()))
            sim = dot / (prof_norm * jd_norm) if prof_norm and jd_norm else 0.0
            score_pct = round(sim * 100, 1)
        jd_top = [t for t, _ in Counter(jd_tokens).most_common(20)]
        prof_top = [t for t, _ in Counter(prof_tokens).most_common(20)]
        missing = [t for t in jd_top if t not in prof_top]
        overlap = [t for t in jd_top if t in prof_top]
        return {
            'score_pct': score_pct,
            'jd_top': jd_top,
            'missing': missing,
            'overlap': overlap
        }

    def build_resume_example(self, jd_text: str) -> str:
        info = self.compute_similarity("", jd_text)
        skills = info['jd_top'][:10]
        skills_markup = "".join(f'<span class="badge badge-skill">{s}</span>' for s in skills)
        first_skill = skills[0] if len(skills) > 0 else 'role requirements'
        bullets = [
            f"Implemented {first_skill} solutions improving key metrics by 20%.",
            f"Built production features using {skills[1] if len(skills)>1 else 'core tools'} with robust testing.",
            f"Optimized pipelines leveraging {skills[2] if len(skills)>2 else 'data processing'} to reduce latency.",
            f"Collaborated cross-functionally to deliver {skills[3] if len(skills)>3 else 'high-impact'} outcomes.",
        ]
        bullet_markup = "".join(f"<li>{b}</li>" for b in bullets)
        return (
            "<div class=\"card mt-3\"><div class=\"card-body\">"
            "<h5 class=\"card-title\">Resume Example Layout</h5>"
            "<div class=\"resume-example\">"
            "<div class=\"block\"><div class=\"section-title\">Summary</div>"
            "<p>Results-driven candidate aligning with JD focus areas. Highlights measurable impact, tools, and outcomes.</p>"
            "</div>"
            "<div class=\"block\"><div class=\"section-title\">Skills</div>"
            f"{skills_markup if skills_markup else '<div class=\"text-muted\">List core technologies from the JD.</div>'}"
            "</div>"
            "<div class=\"block\"><div class=\"section-title\">Experience</div>"
            "<ul>"
            f"{bullet_markup}"
            "</ul>"
            "</div>"
            "<div class=\"block\"><div class=\"section-title\">Projects</div>"
            "<ul>"
            f"<li>Project mapping to JD: used {', '.join(skills[:4])} to deliver measurable results.</li>"
            "<li>Include STAR bullets with metrics, tech stack, and role.</li>"
            "</ul>"
            "</div>"
            "<div class=\"block\"><div class=\"section-title\">Education</div>"
            "<p>Degree, university, year, and relevant coursework aligned to JD.</p>"
            "</div>"
            "</div>"
            "</div></div>"
        )

    def _fallback_recommendations(self, profile_text: str, jd_text: str) -> str:
        try:
            def tokenize(text: str) -> list:
                text = (text or "").lower()
                text = re.sub(r"[^a-z0-9+\-\. ]", " ", text)
                tokens = [t for t in text.split() if len(t) > 2]
                stop = {
                    'and','or','the','for','with','from','this','that','have','has','are','was','were','into','onto','about','your','you','our','their','his','her','its','also','can','will','able','using','use','based','such','per','via','on','in','to','of','as','by','an','a'
                }
                return [t for t in tokens if t not in stop]

            prof_tokens = tokenize(profile_text)
            jd_tokens = tokenize(jd_text)

            prof_counts = Counter(prof_tokens)
            jd_counts = Counter(jd_tokens)

            # Cosine similarity over union vocabulary
            vocab = set(prof_counts) | set(jd_counts)
            if not vocab:
                score_pct = 0.0
            else:
                dot = sum(prof_counts[t] * jd_counts[t] for t in vocab)
                prof_norm = math.sqrt(sum(c*c for c in prof_counts.values()))
                jd_norm = math.sqrt(sum(c*c for c in jd_counts.values()))
                sim = dot / (prof_norm * jd_norm) if prof_norm and jd_norm else 0.0
                score_pct = round(sim * 100, 1)

            # Top terms in JD and overlap/missing analysis
            jd_top = [t for t, _ in jd_counts.most_common(20)]
            prof_top = [t for t, _ in prof_counts.most_common(20)]
            missing = [t for t in jd_top if t not in prof_top]
            overlap = [t for t in jd_top if t in prof_top]

            return (
                f"Summary\n- Similarity score: {score_pct}%\n- Overlapping key terms: "
                + (", ".join(overlap) if overlap else "None detected")
                + "\n\nSpecific Improvements\n- Add or strengthen: "
                + (", ".join(missing[:10]) if missing else "No major gaps detected")
                + "\n- Clarify impact with metrics (e.g., %, x, savings).\n"
                + "- Align wording with JD (mirror phrasing).\n\n"
                + "Focus Areas\n- Emphasize projects mapping to top JD terms.\n"
                + "- Highlight tools and frameworks explicitly.\n"
                + "- Reorder sections to surface relevant experience early.\n\n"
                + "Verdict\n- "
                + ("Can apply now" if score_pct >= 60 else "Needs improvements")
            )
        except Exception:
            return (
                "Summary\n- Unable to compute similarity due to local analysis error.\n\n"
                "Specific Improvements\n- Ensure resume clearly lists tools, frameworks, and outcomes.\n"
                "- Match JD phrasing and emphasize relevant projects.\n\n"
                "Verdict\n- Needs manual review"
            )

    def analyze_profile_vs_jd(self, profile_text: str, jd_text: str) -> str:
        # If client is unavailable (no API key), use fallback immediately
        if self.client is None:
            return self._fallback_recommendations(profile_text, jd_text)
        system_prompt = "You are a resume coach. Provide practical, structured guidance."
        user_prompt = (
            "Analyze the candidate's resume text against the Job Description. "
            "Return: 1) Summary of alignment, 2) Specific improvements (structure-focused), "
            "3) Skills to add/remove, 4) Projects/experience to emphasize, 5) Verdict: 'Can apply now' or 'Needs improvements'.\n\n"
            f"Resume Text:\n{profile_text}\n\nJob Description:\n{jd_text}\n\n"
            "Format your response with clear headings and concise bullet points."
        )
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.7,
            )
            return completion.choices[0].message.content
        except Exception:
            # Gracefully fall back to local heuristic analysis
            return self._fallback_recommendations(profile_text, jd_text)
