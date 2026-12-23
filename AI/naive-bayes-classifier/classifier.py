"""Small, transparent multinomial Naive Bayes text classifier (stdlib only)."""
import math
import re
from collections import Counter, defaultdict


def tokenize(text):
    return re.findall(r"[a-z0-9']+", text.lower())


class NaiveBayes:
    def fit(self, examples):
        if not examples:
            raise ValueError("Provide at least one labeled example")
        self.doc_counts = Counter()
        self.token_counts = defaultdict(Counter)
        self.totals = Counter()
        self.vocab = set()
        for label, text in examples:
            words = tokenize(text)
            self.doc_counts[label] += 1
            self.token_counts[label].update(words)
            self.totals[label] += len(words)
            self.vocab.update(words)
        return self

    def predict(self, text):
        if not hasattr(self, "doc_counts"):
            raise ValueError("Call fit first")
        total_docs = sum(self.doc_counts.values())
        vocab_size = max(len(self.vocab), 1)
        words = tokenize(text)
        scores = {}
        for label, docs in self.doc_counts.items():
            score = math.log(docs / total_docs)
            denominator = self.totals[label] + vocab_size
            for token in words:
                score += math.log((self.token_counts[label][token] + 1) / denominator)
            scores[label] = score
        return max(sorted(scores), key=scores.get)


if __name__ == "__main__":
    training = [
        ("positive", "I love this useful tool"),
        ("positive", "excellent project and great code"),
        ("negative", "I hate this broken tool"),
        ("negative", "awful errors and bad code"),
    ]
    model = NaiveBayes().fit(training)
    for message in ["great useful code", "broken awful tool"]:
        print(f"{message!r}: {model.predict(message)}")
