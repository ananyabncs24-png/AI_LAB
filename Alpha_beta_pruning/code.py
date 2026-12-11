import math

HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    print("\n")
    for i in range(3):
        print(f" {board[i*3]} | {board[i*3+1]} | {board[i*3+2]} ")
        if i < 2:
            print("---+---+---")
    print("\n")


def check_winner(board):
    win_conditions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),  # Rows
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),  # Columns
        (0, 4, 8),
        (2, 4, 6),  # Diagonals
    ]
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] and board[a] != EMPTY:
            return board[a]
    if EMPTY not in board:
        return "Tie"
    return None


def minimax(board, depth, alpha, beta, is_maximizing):
    result = check_winner(board)

    # Terminal states: subtract/add depth so AI prefers faster wins and slower losses
    if result == AI:
        return 10 - depth
    elif result == HUMAN:
        return depth - 10
    elif result == "Tie":
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                eval_score = minimax(board, depth + 1, alpha, beta, False)
                board[i] = EMPTY  # Undo move

                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break  # Beta cut-off
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                eval_score = minimax(board, depth + 1, alpha, beta, True)
                board[i] = EMPTY  # Undo move

                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break  # Alpha cut-off
        return min_eval


def get_best_move(board):
    best_score = -math.inf
    best_move = -1
    alpha = -math.inf
    beta = math.inf

    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, 0, alpha, beta, False)
            board[i] = EMPTY

            if score > best_score:
                best_score = score
                best_move = i
            alpha = max(alpha, best_score)

    return best_move


def play_game():
    board = [EMPTY] * 9
    print("Tic-Tac-Toe: You are X, AI is O.")
    print("Positions are numbered 0 to 8 (top-left to bottom-right).")

    while True:
        print_board(board)
        if check_winner(board):
            break

        # Human turn
        try:
            move = int(input("Enter your move (0-8): "))
            if move < 0 or move > 8 or board[move] != EMPTY:
                print("Invalid move. Try again.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        board[move] = HUMAN
        if check_winner(board):
            print_board(board)
            break

        # AI turn
        print("AI is thinking...")
        ai_move = get_best_move(board)
        board[ai_move] = AI

    winner = check_winner(board)
    if winner == "Tie":
        print("It's a tie!")
    else:
        print(f"{winner} wins!")


if __name__ == "__main__":
    play_game()
