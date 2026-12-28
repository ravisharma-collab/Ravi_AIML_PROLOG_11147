# Experiment 24: Alpha-Beta Pruning vs Plain Min-Max


def plain_minmax(node, depth, is_max, leaves, counts):
    counts["plain"] += 1
    if depth == 0:
        return leaves[node]
    if is_max:
        return max(
            plain_minmax(node * 2, depth - 1, False, leaves, counts),
            plain_minmax(node * 2 + 1, depth - 1, False, leaves, counts),
        )
    return min(
        plain_minmax(node * 2, depth - 1, True, leaves, counts),
        plain_minmax(node * 2 + 1, depth - 1, True, leaves, counts),
    )


def alpha_beta(node, depth, alpha, beta, is_max, leaves, counts):
    counts["ab"] += 1
    if depth == 0:
        return leaves[node]
    if is_max:
        val = float("-inf")
        for i in (0, 1):
            val = max(val, alpha_beta(node * 2 + i, depth - 1, alpha, beta, False, leaves, counts))
            alpha = max(alpha, val)
            if alpha >= beta:
                break
        return val
    val = float("inf")
    for i in (0, 1):
        val = min(val, alpha_beta(node * 2 + i, depth - 1, alpha, beta, True, leaves, counts))
        beta = min(beta, val)
        if alpha >= beta:
            break
    return val


if __name__ == "__main__":
    leaves = [3, 5, 6, 9, 1, 2, 0, -1]
    counts = {"plain": 0, "ab": 0}
    v_plain = plain_minmax(0, 3, True, leaves, counts)
    v_ab = alpha_beta(0, 3, float("-inf"), float("-inf"), True, leaves, counts)
    print("Plain Min-Max:", v_plain, "nodes:", counts["plain"])
    print("Alpha-Beta:   ", v_ab, "nodes:", counts["ab"])
