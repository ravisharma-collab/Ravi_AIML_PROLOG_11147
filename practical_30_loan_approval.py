# Experiment 30: Loan Approval Classifier & Evaluation


def predict_loan(income, credit_score, debt_ratio):
    return 1 if (income >= 35000 and credit_score >= 650 and debt_ratio <= 0.4) else 0


def evaluate(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
    return precision, recall, f1


if __name__ == "__main__":
    applicants = [
        (50000, 720, 0.3),
        (25000, 680, 0.2),
        (60000, 600, 0.3),
        (45000, 700, 0.5),
    ]
    y_true = [1, 0, 0, 0]
    y_pred = [predict_loan(*a) for a in applicants]
    precision, recall, f1 = evaluate(y_true, y_pred)
    print(f"Precision={precision:.4f}, Recall={recall:.4f}, F1={f1:.4f}")
