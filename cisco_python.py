from random import randrange

def display_board(board):
	print("+-------+-------+-------+")
	for i in range(3):
		print("|       |       |       |")
		for j in range(3):
			print("|   ", end="")
			print(board[i][j], end="")
			print("   ", end="")
		print("|\n|       |       |       |")
		print("+-------+-------+-------+")

def enter_move(board):
	free = make_list_of_free_fields(board)
	if free:
		done = False
		while (done == False):
			try:
				move = int(input("Enter your move: "))
				if (move < 1 or move > 9):
					print("Wrong input, try again.")
				else:
					for i in range(3):
						for j in range(3):
							if (board[i][j] == int(move)):
								board[i][j] = 'O'
								done = True
								break
					if (done == False):
						print("Wrong input, try again.")
			except:
				print("Wrong input, try again.")
		return False
	else:
		print("Ex aequo!")
		return True


def make_list_of_free_fields(board):
	free = []
	for i in range(3):
		for j in range(3):
			if (board[i][j] != 'X' and board[i][j] != 'O'):
				free.append((i, j))
	return free

def victory_for(board, sign):
	if (sign == 'X'):
		message = "You lost!"
	else:
		message = "You won!"
	for i in range(3):
		if (board[i][0] == board[i][1] and board[i][0] == board[i][2] and board[i][0] == sign):
			print(message)
			return True
		elif (board[0][i] == board[1][i] and board[0][i] == board[2][i] and board[0][i] == sign):
			print(message)
			return True
		elif (board[0][0] == board[1][1] and board[0][0] == board[2][2] and board[0][0] == sign):
			print(message)
			return True

def draw_move(board):
	free = make_list_of_free_fields(board)
	if free:
		index = randrange(len(free))
		i, j = free[index]
		board[i][j] = 'X'
		return False
	else:
		print("Ex aequo !")
		return True


def main():
	finished = False
	board = []
	i = 1
	for j in range(3):
		row = [i, i + 1, i + 2]
		board.append(row)
		i += 3

	board[1][1] = 'X'
	display_board(board)

	enter_move(board)
	display_board(board)

	while (True):
		finished = draw_move(board)
		if (finished):
			break
		display_board(board)
		finished = victory_for(board, 'X')
		if (finished):
			break
		finished = enter_move(board)
		if (finished):
			break
		display_board(board)
		finished = victory_for(board, 'O')
		if (finished):
			break

main()
