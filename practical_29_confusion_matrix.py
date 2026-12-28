# Experiment 29: Confusion Matrix and Accuracy


def confusion_matrix_accuracy(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    accuracy = (tp + tn) / len(y_true) * 100
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn}, accuracy


if __name__ == "__main__":
    y_true = [1, 0, 1, 1, 0, 1, 0, 0]
    y_pred = [1, 0, 1, 0, 0, 1, 1, 0]
    cm, acc = confusion_matrix_accuracy(y_true, y_pred)
    print(cm, f"Accuracy: {acc:.2f}%")
