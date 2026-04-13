from utils import compress, merge, transpose

def move_left(board):
	new_board = []
	for row in board:
		row = compress(row)
		row = merge(row)
		row = compress(row)
		new_board.append(row)
	return new_board

def move_right(board):
	new_board = []
	for row in board:
		row = row[::-1]
		row = compress(row)
		row = merge(row)
		row = compress(row)
		new_board.append(row[::-1])
	return new_board

def move_up(board):
    board = transpose(board)
    board = move_left(board)
    return transpose(board)

def move_down(board):
    board = transpose(board)
    board = move_right(board)
    return transpose(board)