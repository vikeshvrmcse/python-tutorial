def print_solution(board):
    for row in board:
        print(" ".join("Q" if cell else "." for cell in row))
    print("\n")

def is_safe(board, row, col, N):
    # Check column
    for i in range(row):
        if board[i][col]:  
            return False

    # Check upper-left diagonal
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j]:  
            return False

    # Check upper-right diagonal
    for i, j in zip(range(row, -1, -1), range(col, N)):
        if board[i][j]:  
            return False

    return True

def solve_n_queens(board, row, N):
    if row == N:  # Base case: All queens placed successfully
        print_solution(board)
        return True

    res = False
    for col in range(N):
        if is_safe(board, row, col, N):
            board[row][col] = True  # Place queen
            res = solve_n_queens(board, row + 1, N) or res
            board[row][col] = False  # Backtrack (remove queen)

    return res

def n_queens(N):
    board = [[False] * N for _ in range(N)]
    if not solve_n_queens(board, 0, N):
        print("No solution exists")

# Example: Solve 4-Queens Problem
n_queens(4)
