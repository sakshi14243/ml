# Function to print the chessboard (matrix)
def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))
    print()


# Function to check if a queen can be placed at board[row][col]
def is_safe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


# Backtracking function to place queens
def solve_nqueens(board, row, n):
    # Base case: all queens are placed
    if row == n:
        print("Final N-Queens Matrix:")
        print_board(board)
        return True

    # Try placing queen in all columns of the current row
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1  # Place queen
            if solve_nqueens(board, row + 1, n):  # Recur for next row
                return True
            board[row][col] = 0  # Backtrack if placing here leads to no solution
    return False


# Main program
n = int(input("Enter the number of queens (N): "))

# Initialize the board with 0s
board = [[0 for _ in range(n)] for _ in range(n)]

# Take position for the first queen
first_row = int(input("Enter row index for the first Queen (0 to N-1): "))
first_col = int(input("Enter column index for the first Queen (0 to N-1): "))

# Place the first queen
board[first_row][first_col] = 1

# Start solving from the next row
if not solve_nqueens(board, 0 if first_row != 0 else 1, n):
    print("No solution exists for the given first queen position.")
