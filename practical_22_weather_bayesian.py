# Experiment 22: Probabilistic Weather Prediction

PRIOR = {"Sunny": 0.5, "Rainy": 0.3, "Cloudy": 0.2}
HUMIDITY = {
    "Sunny": {"Low": 0.7, "Medium": 0.25, "High": 0.05},
    "Rainy": {"Low": 0.05, "Medium": 0.25, "High": 0.7},
    "Cloudy": {"Low": 0.2, "Medium": 0.5, "High": 0.3},
}
TEMP = {
    "Sunny": {"Hot": 0.6, "Mild": 0.3, "Cool": 0.1},
    "Rainy": {"Hot": 0.1, "Mild": 0.4, "Cool": 0.5},
    "Cloudy": {"Hot": 0.2, "Mild": 0.5, "Cool": 0.3},
}


def predict_weather(humidity, temp):
    scores = {
        state: PRIOR[state] * HUMIDITY[state][humidity] * TEMP[state][temp]
        for state in PRIOR
    }
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}


if __name__ == "__main__":
    print(predict_weather("High", "Cool"))
