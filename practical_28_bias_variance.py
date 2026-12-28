# Experiment 28: Bias-Variance Tradeoff


def threshold_classifier(values, threshold):
    return [1 if v >= threshold else 0 for v in values]


if __name__ == "__main__":
    X = [0.1, 0.3, 0.5, 0.7, 0.9]
    y = [0, 0, 1, 1, 1]
    for t in [0.2, 0.5, 0.8]:
        preds = threshold_classifier(X, t)
        errors = sum(int(p != a) for p, a in zip(preds, y))
        print(f"threshold={t}: errors={errors}, preds={preds}")
