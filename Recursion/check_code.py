def is_safe(board, row, col, N):
    # Check if there is a queen in the same column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    # Check upper right diagonal
    for i, j in zip(range(row, -1, -1), range(col, N)):
        if board[i][j] == 1:
            return False

    return True


def solve_n_queens_util(board, row, N):
    # Base case: If all queens are placed, return True
    if row == N:
        return True

    for col in range(N):
        if is_safe(board, row, col, N):
            # Place this queen in board[row][col]
            board[row][col] = 1

            # Recur to place rest of the queens
            if solve_n_queens_util(board, row + 1, N):
                return True

            # If placing queen in board[row][col] doesn't lead to a solution,
            # then remove the queen from board[row][col]
            board[row][col] = 0

    # If the queen can't be placed in any column in this row, then return False
    return False


def solve_n_queens(N):
    # Initialize the board
    board = [[0] * N for _ in range(N)]

    # Call the helper function to solve the problem
    if not solve_n_queens_util(board, 0, N):
        print("Solution does not exist")
        return False

    # Print the solution
    print("Solution exists and is as follows:")
    for row in board:
        print(" ".join(map(str, row)))

    return True


# Example usage:
n = 8
solve_n_queens(n)
