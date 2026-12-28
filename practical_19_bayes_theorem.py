# Experiment 19: Bayes' Theorem for Diagnostic Scenario


def posterior_probability(prior, sensitivity, false_positive_rate):
    numerator = sensitivity * prior
    denominator = (sensitivity * prior) + (false_positive_rate * (1.0 - prior))
    return numerator / denominator if denominator else 0.0


if __name__ == "__main__":
    p_disease = 0.01
    p_pos_given_disease = 0.95
    p_pos_given_no_disease = 0.05
    p_disease_given_pos = posterior_probability(p_disease, p_pos_given_disease, p_pos_given_no_disease)
    print(f"P(Disease | Positive) = {p_disease_given_pos:.4f}")
