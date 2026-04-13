import random
from utils import clear

def new_tile(board):
    """Sinh thêm 1 ô mới ngẫu nhiên (2 hoặc 4)"""
    empty = [(i, j) for i in range(4) for j in range(4) if board[i][j] == 0]
    if empty:
        i, j = random.choice(empty)
        board[i][j] = random.choice([2, 4])

def print_board(board):
    """In bảng ra console"""
    clear()
    print("🎮 2048 GAME by ChatGPT 🎮\n")
    for row in board:
        print("+------+------+------+------+")
        print("|" + "|".join(f"{num:^6}" if num != 0 else "      " for num in row) + "|")
    print("+------+------+------+------+")

def is_game_over(board):
    """Kiểm tra còn nước đi không"""
    for i in range(4):
        for j in range(4):
            if board[i][j] == 0:
                return False
            if i < 3 and board[i][j] == board[i + 1][j]:
                return False
            if j < 3 and board[i][j] == board[i][j + 1]:
                return False
    return True
