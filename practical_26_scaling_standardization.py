# Experiment 26: Min-Max Scaling and Standardization
import math


def min_max_scaling(data):
    lo, hi = min(data), max(data)
    return [(x - lo) / (hi - lo) for x in data] if hi != lo else [0.0 for _ in data]


def standardization(data):
    mean = sum(data) / len(data)
    std = math.sqrt(sum((x - mean) ** 2 for x in data) / len(data))
    return [(x - mean) / std for x in data] if std != 0 else [0.0 for _ in data]


if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print("Min-Max:", min_max_scaling(data))
    print("Standardized:", standardization(data))
