board = [
    [".", ".", "."],
    [".", ".", "."],
    [".", ".", "."],
]
board[1][1] = "X"
board[0][2] = "O"
board[2][0] = "X"

print(board[0])
print(board[0][2])
for row in board:
    print(" ".join(row))
