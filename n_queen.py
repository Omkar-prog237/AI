def print_solution(board, n):
    for i in range(n):
        for j in range(n):
            print("Q" if board[i][j] else ".", end=" ")
        print()
    print()

def is_safe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col]:
            return False

    # Check upper left diagonal
    for i, j in zip(range(row-1, -1, -1), range(col-1, -1, -1)):
        if board[i][j]:
            return False

    # Check upper right diagonal
    for i, j in zip(range(row-1, -1, -1), range(col+1, n)):
        if board[i][j]:
            return False

    return True

def solve_nqueens_backtracking(board, row, n):
    if row == n:  # All queens placed
        print_solution(board, n)
        return

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            solve_nqueens_backtracking(board, row+1, n)
            board[row][col] = 0  # backtrack

n = 4  # try with 4 queens
board = [[0]*n for _ in range(n)]
print("Solutions using Backtracking:")
solve_nqueens_backtracking(board, 0, n)
