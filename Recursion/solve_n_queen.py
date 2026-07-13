def is_safe(board, row, col, N):
    for i in range(row):
        if board[i][col] == 1:
            return False
    for i, j, in zip(range(row, -1, -1), (col, -1, -1)):
        if board[i][j] == 1:
            return False
    for i, j in zip(range(row, -1, -1), range(col, N)):
        if board[i][j] == 1:
            return False
    return True


def solve_n_queen_util(board, row, N):
    if row == N:
        return True
    for col in range(N):
        if is_safe(board, row, col, N):
            board[row][col] = 1
            if solve_n_queen_util(board, row + 1, N):
                return True
        board[row][col] = 0
    return False


def solve_n_queen(N):
    board = [[0] * N for _ in range(N)]
    if not solve_n_queen_util(board, 0, N):
        return "Solution does not exist"
    for row in board:
        print(" ".join(map(str, row)))
    return "Solution exist"


n = 8
solve_n_queen(n)
