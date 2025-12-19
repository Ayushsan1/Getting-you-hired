import requests
from bs4 import BeautifulSoup

class NewsScraper:
    def fetch_kdnuggets_top(self, n: int = 10):
        url = "https://www.kdnuggets.com/"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        links = []
        for a in soup.find_all("a", href=True):
            href = a["href"]
            txt = (a.get_text(strip=True) or "")
            if not txt or len(txt) < 5:
                continue
            if href.startswith("/"):
                href = url.rstrip("/") + href
            if not href.startswith("http"):
                continue
            if "kdnuggets.com" not in href:
                continue
            if href.endswith(".jpg") or href.endswith(".png") or href.endswith(".gif"):
                continue
            if txt.lower() in {"advertise", "contact", "privacy", "about"}:
                continue
            links.append({"title": txt, "url": href})
        seen = set()
        unique = []
        for item in links:
            key = item["url"]
            if key in seen:
                continue
            seen.add(key)
            unique.append(item)
        return unique[:n]

    def fetch_kdnuggets_top_by_topic(self):
        topics = {
            "AI": ["ai", "artificial intelligence"],
            "Machine Learning": ["machine learning", "ml"],
            "Deep Learning": ["deep learning", "dl", "neural"],
            "Data Science": ["data science", "data scientist"],
            "Big Data": ["big data", "data engineering", "data pipeline"],
            "NLP": ["nlp", "natural language", "llm", "language model"],
            "MLOps": ["mlops", "model ops", "model deployment", "monitoring"],
            "Python": ["python", "pandas", "numpy", "scikit", "sklearn"],
            "Visualization": ["visualization", "viz", "plot", "chart", "matplotlib"],
            "Statistics": ["statistics", "statistical", "probability", "bayesian"]
        }
        url = "https://www.kdnuggets.com/"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        links = []
        for a in soup.find_all("a", href=True):
            href = a["href"]
            txt = (a.get_text(strip=True) or "")
            if not txt or len(txt) < 5:
                continue
            t = txt.lower()
            if href.startswith("/"):
                href = url.rstrip("/") + href
            if not href.startswith("http"):
                continue
            if "kdnuggets.com" not in href:
                continue
            if href.endswith(".jpg") or href.endswith(".png") or href.endswith(".gif"):
                continue
            if txt.lower() in {"advertise", "contact", "privacy", "about"}:
                continue
            links.append({"title": txt, "url": href, "t": t})
        by_topic = {}
        for topic, kws in topics.items():
            for item in links:
                if any(kw in item["t"] for kw in kws):
                    by_topic[topic] = {"topic": topic, "title": item["title"], "url": item["url"]}
                    break
        return list(by_topic.values())
