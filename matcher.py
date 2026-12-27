import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Skill name -> ways it may be written. Add your own here.
SKILLS = {
    "Python": ["python"], "Java": ["java"], "C++": ["c++"],
    "JavaScript": ["javascript"], "HTML": ["html"], "CSS": ["css"],
    "React": ["react", "react.js", "reactjs"], "Node.js": ["node.js", "nodejs"],
    "SQL": ["sql", "mysql", "postgresql"], "MongoDB": ["mongodb"],
    "Git": ["git", "github"], "Docker": ["docker"],
    "AWS": ["aws", "amazon web services"], "Linux": ["linux"],
    "Flask": ["flask"], "Django": ["django"],
    "REST APIs": ["rest api", "rest apis", "restful"],
    "Machine learning": ["machine learning"], "Deep learning": ["deep learning"],
    "Pandas": ["pandas"], "Data structures": ["data structures"],
    "Communication": ["communication"], "Teamwork": ["teamwork", "collaboration"],
}


def find_skills(text):
    text = " ".join(text.lower().split())
    return {
        name for name, forms in SKILLS.items()
        if any(re.search(rf"(?<![\w+]){re.escape(f)}(?![\w+])", text) for f in forms)
    }


def similarity(a, b):
    try:
        vectors = TfidfVectorizer(stop_words="english").fit_transform([a, b])
    except ValueError:  # no usable words
        return 0.0
    return float(cosine_similarity(vectors[0], vectors[1])[0, 0])


def match(resume, job):
    wanted, have = find_skills(job), find_skills(resume)
    score = similarity(resume, job)
    if wanted:
        score = 0.7 * len(wanted & have) / len(wanted) + 0.3 * score
    return {
        "score": round(score * 100),
        "matched": sorted(wanted & have),
        "missing": sorted(wanted - have),
    }