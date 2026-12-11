from Script import *
from copy import deepcopy
import random

def evaluate_board(board):
    if check_fours(board, "X"):
        return float("Inf")
    elif check_fours(board, "O"):
        return -float("Inf")
    else:
        x_two_streak = 0
        o_two_streak = 0
        for row in range(len(board)-1):
            for col in range(len(board[0])):
                # Check the value of board[row][col]
                if board[row][col]=="X" and board[row+1][col]=="X":
                    x_two_streak += 1
                elif board[row][col]=="O" and board[row+1][col]=="O":
                    o_two_streak += 1
        return x_two_streak-o_two_streak

def minimax(input_board, is_maximizing, depth, alpha, beta):
    # Base case - the game is over, so we return the value of the board
    if game_over(input_board) or depth == 0:
        return [evaluate_board(input_board), ""]
    best_move = ""
    if is_maximizing == True:
        best_value = -float("Inf")
        symbol = "X"
    else:
        best_value = float("Inf")
        symbol = "O"
    moves = valid_moves(input_board)
    random.shuffle(moves)
    best_move = moves[0]
    for move in moves:
        new_board = deepcopy(input_board)
        add_piece(new_board, symbol, move)
        hypothetical_value = minimax(new_board, not is_maximizing, depth - 1,alpha,beta)[0]
        if is_maximizing == True and hypothetical_value > best_value:
            best_value = hypothetical_value
            alpha = max(alpha, best_value)
            best_move = move
        if is_maximizing == False and hypothetical_value < best_value:
            best_value = hypothetical_value
            beta = min(beta, best_value)
            best_move = move
        if alpha >= beta:
            break
    return [best_value, best_move]

#Setup function for running a two player game
def play_game():
  current_board = [[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "]]

  Turn = "X"
  Winner = ""
  while(not game_over(current_board)):
    print_board(current_board)
    print(valid_moves(current_board))
    col = int(input("It is " + Turn + "'s turn, please select a column: \n" ))
    while valid_column(current_board, col) == False:
      col = int(input("Please select a valid column: \n"))
    
    add_piece(current_board, Turn, col)
    if check_fours(current_board,Turn):
      Winner = Turn
      break
    computer_move = minimax(current_board, False, 3, -float("Inf"), float("Inf"))
    add_piece(current_board, "O", computer_move[1])
    if check_fours(current_board,"O"):
        Winner = "O"

  print_board(current_board)
  if Winner == "":
    print("It was a tie!")
  else:
    print("The winner was " + Winner + "!")

play_game()