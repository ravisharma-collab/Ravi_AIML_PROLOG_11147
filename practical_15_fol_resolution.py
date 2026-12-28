# Experiment 15: Resolution Principle and Unification in FOL

def unify_terms(t1, t2, subst):
    t1 = subst.get(t1, t1)
    t2 = subst.get(t2, t2)
    if t1 == t2:
        return subst
    if t1.islower():
        subst[t1] = t2
        return subst
    if t2.islower():
        subst[t2] = t1
        return subst
    return None


def unify(lit1, lit2):
    neg1, pred1, args1 = lit1
    neg2, pred2, args2 = lit2
    if pred1 != pred2 or len(args1) != len(args2):
        return None
    subst = {}
    for a, b in zip(args1, args2):
        subst = unify_terms(a, b, subst)
        if subst is None:
            return None
    return subst


def apply_subst(clause, subst):
    result = set()
    for neg, pred, args in clause:
        new_args = tuple(subst.get(a, a) for a in args)
        result.add((neg, pred, new_args))
    return frozenset(result)


def resolve(c1, c2):
    resolvents = []
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0]:
                subst = unify(l1, l2)
                if subst is not None:
                    new_c = (apply_subst(c1 - {l1}, subst) | apply_subst(c2 - {l2}, subst))
                    resolvents.append(frozenset(new_c))
    return resolvents


def prove_by_resolution(kb, negated_goal):
    clauses = set(kb) | {negated_goal}
    while True:
        new_clauses = set()
        clause_list = list(clauses)
        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):
                for r in resolve(clause_list[i], clause_list[j]):
                    if len(r) == 0:
                        return True
                    if r not in clauses:
                        new_clauses.add(r)
        if not new_clauses:
            return False
        clauses |= new_clauses


if __name__ == "__main__":
    # Human(socrates), ~Human(x) v Mortal(x) |- Mortal(socrates)
    kb = [
        frozenset({(False, "Human", ("socrates",))}),
        frozenset({(True, "Human", ("x",)), (False, "Mortal", ("x",))}),
    ]
    neg_goal = frozenset({(True, "Mortal", ("socrates",))})
    print("Proved:", prove_by_resolution(kb, neg_goal))
