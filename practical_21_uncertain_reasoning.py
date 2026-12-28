# Experiment 21: Uncertain Reasoning with Confidence Factors / Weights


def combine_cf(cf1, cf2):
    if cf1 > 0 and cf2 > 0:
        return cf1 + cf2 * (1.0 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1.0 + cf1)
    return (cf1 + cf2) / (1.0 - min(abs(cf1), abs(cf2)))


def evaluate(rule_weights_and_cfs):
    combined = 0.0
    for weight, cf in rule_weights_and_cfs:
        combined = combine_cf(combined, weight * cf)
    return combined


if __name__ == "__main__":
    print("Combined CF:", evaluate([(0.8, 0.9), (0.7, 0.6), (0.5, -0.3)]))
