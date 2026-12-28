# Experiment 13: Blocks World Problem
# Check validity of stacking states (on, clear, on_table).

blocks = {"A", "B", "C"}
on = {"A": "B"}          # A is on B
on_table = {"B", "C"}    # B and C are on the table
clear = {"A", "C"}       # Nothing is on A or C


def is_valid_state(blocks, on, on_table, clear):
    for b in blocks:
        in_on = b in on
        in_table = b in on_table
        if in_on == in_table:
            return False
    for top, bottom in on.items():
        if top not in blocks or bottom not in blocks or top == bottom:
            return False
    # Cycle check
    for start in blocks:
        visited = set()
        curr = start
        while curr in on:
            if curr in visited:
                return False
            visited.add(curr)
            curr = on[curr]
    # Clear check
    supported = set(on.values())
    for b in clear:
        if b not in blocks or b in supported:
            return False
    for b in supported:
        if b in clear:
            return False
    return True


if __name__ == "__main__":
    print("Valid:", is_valid_state(blocks, on, on_table, clear))
