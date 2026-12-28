# Experiment 20: Bayesian Network (Burglary-Alarm Problem)
from itertools import product

P_B = {True: 0.001, False: 0.999}
P_E = {True: 0.002, False: 0.998}
P_A = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001,
}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}


def joint_probability(b, e, a, j, m):
    pa = P_A[(b, e)] if a else 1.0 - P_A[(b, e)]
    pj = P_J[a] if j else 1.0 - P_J[a]
    pm = P_M[a] if m else 1.0 - P_M[a]
    return P_B[b] * P_E[e] * pa * pj * pm


def posterior(query_var, query_val, evidence):
    names = ["B", "E", "A", "J", "M"]
    num = 0.0
    den = 0.0
    for vals in product([False, True], repeat=5):
        assign = dict(zip(names, vals))
        if all(assign[k] == v for k, v in evidence.items()):
            p = joint_probability(**{k.lower(): v for k, v in assign.items()})
            den += p
            if assign[query_var] == query_val:
                num += p
    return num / den if den else 0.0


if __name__ == "__main__":
    print("Joint P(B=T,E=F,A=T,J=T,M=T):", joint_probability(True, False, True, True, True))
    print("Posterior P(B=T | J=T, M=T):", posterior("B", True, {"J": True, "M": True}))
