# Experiment 16: Semantic Network and Forward Chaining

graph = {
    "dog": [("is_a", "mammal")],
    "mammal": [("is_a", "animal"), ("has", "backbone")],
    "animal": [("is_a", "living_thing")],
}

rules = [
    ("is_a", "is_a", "is_a"),
    ("is_a", "has", "has"),
]


def forward_chain(net):
    facts = set()
    for subj, edges in net.items():
        for rel, obj in edges:
            facts.add((subj, rel, obj))

    added = True
    while added:
        added = False
        new_facts = set(facts)
        for s1, r1, o1 in facts:
            for s2, r2, o2 in facts:
                if o1 == s2:
                    for rule_r1, rule_r2, out_r in rules:
                        if r1 == rule_r1 and r2 == rule_r2:
                            triple = (s1, out_r, o2)
                            if triple not in new_facts:
                                new_facts.add(triple)
                                added = True
        facts = new_facts
    return sorted(facts)


if __name__ == "__main__":
    for f in forward_chain(graph):
        print(f)
