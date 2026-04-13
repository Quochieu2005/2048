from board import new_tile, print_board, is_game_over
from moves import move_left, move_right, move_up, move_down

def main():
    # Tạo bảng trống
    board = [[0] * 4 for _ in range(4)]
    new_tile(board)
    new_tile(board)

    while True:
        print_board(board)
        move = input("\nNhập hướng (W/A/S/D): ").lower()

        if move not in ['w', 'a', 's', 'd']:
            print("❗ Nhập sai! Hãy nhập W, A, S hoặc D.")
            continue

        old_board = [row[:] for row in board]

        if move == 'a':
            board = move_left(board)
        elif move == 'd':
            board = move_right(board)
        elif move == 'w':
            board = move_up(board)
        elif move == 's':
            board = move_down(board)

        # Nếu có thay đổi -> sinh ô mới
        if board != old_board:
            new_tile(board)

        if is_game_over(board):
            print_board(board)
            print("\n💀 Hết nước đi! Game Over 💀")
            break

if __name__ == "__main__":
    main()
