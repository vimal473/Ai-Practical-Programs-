# Practical 8: N-Queens problem (Backtracking)

def is_safe(board, row, col):
    for r in range(row):
        c = board[r]
        if c == col or abs(c - col) == abs(r - row):
            return False
    return True

def solve(n, row=0, board=None, solutions=None):
    if board is None: board = [-1] * n
    if solutions is None: solutions = []
    if row == n:
        solutions.append(board[:])
        return solutions
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            solve(n, row + 1, board, solutions)
            board[row] = -1          # backtrack
    return solutions

def print_board(board):
    n = len(board)
    for r in range(n):
        print(' '.join('Q' if board[r] == c else '.' for c in range(n)))
    print()

if __name__ == "__main__":
    n = int(input("Enter N: "))
    sols = solve(n)
    print(f"\nTotal solutions for {n}-Queens: {len(sols)}\n")
    if sols:
        print("First solution:")
        print_board(sols[0])
