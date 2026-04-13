import os

def clear():
	os.system('cls' if os.name == 'nt' else 'clear')

def compress(row):
	"""Dồn các số về bên trái, loại bỏ ô trống"""
	new_row = [num for num in row if num != 0]
	new_row += [0] * (4 - len(new_row))
	return new_row

def merge(row):
	"""Gộp các ô liền nhau có cùng giá trị"""
	for i in range(3):
		if row[i] != 0 and row[i] == row[i + 1]:
			row[i] *= 2
			row[i + 1] = 0
	return row

def transpose(board):
	"""Chuyển hàng thành cột(hỗ trợ di chuyển lên/xuống)"""
	return [list(row) for row in zip(*board)]