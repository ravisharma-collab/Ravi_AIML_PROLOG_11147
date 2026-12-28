# Experiment 23: 3x3 Tic-Tac-Toe Agent using Min-Max

WINS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def winner(board):
    for a, b, c in WINS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return "DRAW" if " " not in board else None


def minimax(board, is_max):
    w = winner(board)
    if w == "X":
        return 1
    if w == "O":
        return -1
    if w == "DRAW":
        return 0

    if is_max:
        best = -999
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = max(best, minimax(board, False))
                board[i] = " "
        return best
    else:
        best = 999
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = min(best, minimax(board, True))
                board[i] = " "
        return best


def best_move(board):
    best_score = -999
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move


if __name__ == "__main__":
    board = ["X", "O", "X", " ", "O", " ", " ", " ", " "]
    print("Best move for X:", best_move(board))
