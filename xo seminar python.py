board = [" " for _ in range(9)]



def print_board():
    print()
    for i in range(3):
        row = " | ".join(board[i*3:(i+1)*3])
        print(row)
        if i < 2:
            print("--+---+--")
    print()

    
    
def check_win(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],   # rows
        [0,3,6], [1,4,7], [2,5,8],   # columns
        [0,4,8], [2,4,6]             # diagonals
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False


 
def check_draw():
    return all(cell != " " for cell in board)




def tic_tac_toe():
    current_player = "X"
    print("Let's play Tic-Tac-Toe!")
    print_board()

    while True:
        try:
            move = int(input(f"Player {current_player}, enter your move (0-8): "))
            if move < 0 or move > 8 or board[move] != " ":
                print("Invalid move. Try again.")
                continue
            board[move] = current_player
            print_board()

            if check_win(current_player):
                print(f" Player {current_player} wins!")
                break
            if check_draw():
                print(" It's a draw!")
                break

            current_player = "O" if current_player == "X" else "X"
        except ValueError:
            print("Please enter a number between 0 and 8.")

tic_tac_toe()
