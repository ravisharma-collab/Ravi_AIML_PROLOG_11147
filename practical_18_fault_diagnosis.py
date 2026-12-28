# Experiment 18: Rule-Based Expert System for Fault Diagnosis (Car Trouble)

RULES = [
    ({"engine_won_start", "lights_dim"}, "Dead battery or corroded terminals"),
    ({"engine_won_start", "lights_bright", "clicking_sound"}, "Faulty starter motor"),
    ({"engine_cranks", "no_fuel_smell"}, "Fuel pump or fuel filter issue"),
    ({"engine_stalls", "battery_light_on"}, "Alternator failure"),
    ({"high_temperature", "steam_from_hood"}, "Coolant leak or overheating"),
]


def diagnose(symptoms):
    s = set(symptoms)
    matches = [conclusion for req, conclusion in RULES if req.issubset(s)]
    return matches or ["No matching rule found"]


if __name__ == "__main__":
    print(diagnose(["engine_won_start", "lights_dim"]))
