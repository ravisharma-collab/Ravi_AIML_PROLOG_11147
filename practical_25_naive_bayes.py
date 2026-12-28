# Experiment 25: Naive Bayes Classifier
from collections import defaultdict


class NaiveBayes:
    def fit(self, X, y):
        self.class_counts = defaultdict(int)
        self.word_counts = defaultdict(lambda: defaultdict(int))
        self.total_words = defaultdict(int)
        self.vocab = set()
        self.n = len(y)
        for doc, label in zip(X, y):
            self.class_counts[label] += 1
            for w in doc:
                self.vocab.add(w)
                self.word_counts[label][w] += 1
                self.total_words[label] += 1

    def predict_proba(self, doc):
        v = len(self.vocab)
        probs = {}
        for label, count in self.class_counts.items():
            p = count / self.n
            for w in doc:
                p *= (self.word_counts[label][w] + 1) / (self.total_words[label] + v)
            probs[label] = p
        total = sum(probs.values())
        return {k: v_ / total for k, v_ in probs.items()}


if __name__ == "__main__":
    X = [["buy", "offer"], ["free", "win"], ["team", "meeting"], ["project", "report"]]
    y = ["spam", "spam", "ham", "ham"]
    clf = NaiveBayes()
    clf.fit(X, y)
    print(clf.predict_proba(["free", "meeting"]))
