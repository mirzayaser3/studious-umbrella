"""Content-based recommendations using cosine similarity (stdlib only)."""
import math
from collections import Counter


def tokens(description):
    return Counter(description.lower().split())


def cosine(a, b):
    dot = sum(value * b.get(token, 0) for token, value in a.items())
    norm_a = math.sqrt(sum(x * x for x in a.values()))
    norm_b = math.sqrt(sum(x * x for x in b.values()))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def recommend(query, catalog, limit=3):
    query_vector = tokens(query)
    matches = [
        (cosine(query_vector, tokens(description)), title)
        for title, description in catalog.items()
    ]
    return sorted(matches, key=lambda match: (-match[0], match[1]))[:limit]


if __name__ == "__main__":
    projects = {
        "Kubernetes": "containers deployment scaling infrastructure",
        "Machine learning": "classification models data python",
        "Observability": "metrics monitoring containers traces",
        "Web API": "python backend http services",
    }
    for score, project in recommend("containers monitoring metrics", projects):
        print(f"{score:.3f} {project}")
