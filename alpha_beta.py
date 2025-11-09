import math

# Display the board
def print_board(board):
    print()
    for i in range(3):
        print(board[3*i], "|", board[3*i+1], "|", board[3*i+2])
        if i < 2:
            print("---------")
    print()

# Check for a winner
def check_winner(board):
    win_states = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for state in win_states:
        if board[state[0]] == board[state[1]] == board[state[2]] != ' ':
            return board[state[0]]
    if ' ' not in board:
        return 'Draw'
    return None

# Minimax with alpha-beta pruning
def minimax(board, depth, alpha, beta, is_maximizing):
    winner = check_winner(board)
    if winner == 'X':
        return 1
    elif winner == 'O':
        return -1
    elif winner == 'Draw':
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                eval = minimax(board, depth+1, alpha, beta, False)
                board[i] = ' '
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break  # prune
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                eval = minimax(board, depth+1, alpha, beta, True)
                board[i] = ' '
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break  # prune
        return min_eval

# Find best move for AI (X)
def best_move(board):
    best_val = -math.inf
    move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            move_val = minimax(board, 0, -math.inf, math.inf, False)
            board[i] = ' '
            if move_val > best_val:
                best_val = move_val
                move = i
    return move

# Main game
board = [' '] * 9
print("Tic-Tac-Toe using Minimax with Alpha-Beta Pruning!")
print_board(board)

while True:
    # Human move
    human_move = int(input("Enter your move (0-8): "))
    if board[human_move] != ' ':
        print("Invalid move! Try again.")
        continue
    board[human_move] = 'O'

    print_board(board)
    if check_winner(board):
        break

    # AI move
    move = best_move(board)
    board[move] = 'X'
    print("AI chooses position:", move)
    print_board(board)

    if check_winner(board):
        break

winner = check_winner(board)
if winner == 'Draw':
    print("It's a Draw!")
else:
    print(f"Winner is: {winner}")
