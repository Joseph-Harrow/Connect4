from .evaluators import *
from .script import *
from copy import deepcopy
import random

#Base function for evaluator, returning very high/low values if game is won, and
#evaluating with the proper evaluator function if not
def evaluator_base(board,func,*args):
    if check_fours(board, "X"):
        return float("Inf")
    elif check_fours(board, "O"):
        return -float("Inf")
    else:
        return func(board,*args)

#Implementation of minimax algorithm for choosing best move
def minimax(input_board, is_maximizing, depth, alpha, beta, evaluator_func, *args):
    # Base case - the game is over, so we return the value of the board
    if game_over(input_board) or depth == 0:
        return [evaluator_base(input_board,evaluator_func,*args), ""]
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
        hypothetical_value = minimax(new_board, not is_maximizing, depth - 1,alpha,beta,evaluator_func,*args)[0]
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

#Setup function for running a single player game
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
    computer_move = minimax(current_board, False, 3, -float("Inf"), float("Inf"),combine_streaks)
    add_piece(current_board, "O", computer_move[1])
    if check_fours(current_board,"O"):
        Winner = "O"

  print_board(current_board)
  if Winner == "":
    print("It was a tie!")
  else:
    print("The winner was " + Winner + "!")