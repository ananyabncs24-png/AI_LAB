
board = [' '] * 9

def display():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("---------")

def win(player):
    combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for a, b, c in combinations:
        if board[a] == board[b] == board[c] == player:
            return True

    return False

def minimax(isMax):

    if win('O'):
        return 1

    if win('X'):
        return -1

    if ' ' not in board:
        return 0

    if isMax:
        best = -float('inf')

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = max(best, minimax(False))
                board[i] = ' '

        return best

    else:
        best = float('inf')

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = min(best, minimax(True))
                board[i] = ' '

        return best

def agent_move():
    best = -float('inf')
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '

            if score > best:
                best = score
                move = i

    board[move] = 'O'

# Main program

print("Positions:")
print("1 | 2 | 3")
print("4 | 5 | 6")
print("7 | 8 | 9")

while True:

    pos = int(input("Enter your position: ")) - 1

    if pos not in range(9) or board[pos] != ' ':
        print("Invalid move!")
        continue

    board[pos] = 'X'
    display()

    if win('X'):
        print("Player wins!")
        break

    if ' ' not in board:
        print("Draw!")
        break

    print("\nAgent's move:")
    agent_move()
    display()

    if win('O'):
        print("Agent wins!")
        break

    if ' ' not in board:
        print("Draw!")
        break
