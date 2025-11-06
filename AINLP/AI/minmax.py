import math

# Players
HUMAN = "O"
AI = "X"
EMPTY = " "

# Initialize board
board = [[EMPTY, EMPTY, EMPTY],
         [EMPTY, EMPTY, EMPTY],
         [EMPTY, EMPTY, EMPTY]]

# Print the board
def print_board(b):
    for row in b:
        print("|".join(row))
        print("-"*5)

# Check winner
def check_winner(b):
    # Rows
    for row in b:
        if row[0] == row[1] == row[2] != EMPTY:
            return row[0]

    # Cols
    for col in range(3):
        if b[0][col] == b[1][col] == b[2][col] != EMPTY:
            return b[0][col]

    # Diagonals
    if b[0][0] == b[1][1] == b[2][2] != EMPTY:
        return b[0][0]
    if b[0][2] == b[1][1] == b[2][0] != EMPTY:
        return b[0][2]

    return None

# Check if moves left
def is_moves_left(b):
    for row in b:
        if EMPTY in row:
            return True
    return False

# Minimax Algorithm
def minimax(b, depth, is_maximizing):
    winner = check_winner(b)
    if winner == AI:
        return 10 - depth
    if winner == HUMAN:
        return depth - 10
    if not is_moves_left(b):
        return 0

    if is_maximizing:  # AI turn
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if b[i][j] == EMPTY:
                    b[i][j] = AI
                    score = minimax(b, depth+1, False)
                    b[i][j] = EMPTY
                    best = max(best, score)
        return best
    else:  # Human turn
        best = math.inf
        for i in range(3):
            for j in range(3):
                if b[i][j] == EMPTY:
                    b[i][j] = HUMAN
                    score = minimax(b, depth+1, True)
                    b[i][j] = EMPTY
                    best = min(best, score)
        return best

# Find best move for AI
def find_best_move(b):
    best_val = -math.inf
    best_move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if b[i][j] == EMPTY:
                b[i][j] = AI
                move_val = minimax(b, 0, False)
                b[i][j] = EMPTY
                if move_val > best_val:
                    best_move = (i, j)
                    best_val = move_val
    return best_move

# Play game
def play():
    while True:
        print_board(board)
        
        # Human move
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter col (0-2): "))
        if board[row][col] == EMPTY:
            board[row][col] = HUMAN
        else:
            print("Invalid move!")
            continue

        if check_winner(board) == HUMAN:
            print_board(board)
            print("You win!")
            break
        if not is_moves_left(board):
            print_board(board)
            print("Draw!")
            break

        # AI move
        print("AI is making a move...")
        move = find_best_move(board)
        board[move[0]][move[1]] = AI

        if check_winner(board) == AI:
            print_board(board)
            print("AI wins!")
            break
        if not is_moves_left(board):
            print_board(board)
            print("Draw!")
            break

play()
