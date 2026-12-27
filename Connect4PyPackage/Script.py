
#Function to display a game board in command line
def print_board(board):
  #Add Header
  header = ' '
  for num in range(1, len(board[0]) + 1):
      header += ' '+ str(num) +'  '
  print(header)
  print('+---' * (len(board[0])) + '+')

  #Add Active Game Board
  for row in range(len(board)):
    print('|   ' * (len(board[0]) +1))
    mid_row = ""
    for i in range(len(board[0])):
      mid_row += '| ' + str(board[row][i]+ ' ')
    print(mid_row + '|')
    print('|   ' * (len(board[0]) +1))
    print('+---' * (len(board[0])) + '+')

#Function to check if column can have a piece added
def valid_column(board, column):
  valid = True
  #Check column not full
  if board[0][column-1] != " ":
    valid = False
  #Check valid column
  if column < 1 or column > 7:
    valid = False
  return valid

#Function to get all columns in which a piece can be placed
def valid_moves(board):
  columns = []
  for index in range(1,len(board[0])+1):
    if valid_column(board,index):
      columns.append(index)
  return columns

#Function to add a game piece into an already-validated column
def add_piece(board, piece, column):  
  #Add piece to lowest empty row
  top_empty=""
  for i in range(len(board)):
    if board[i][column-1]==" " and i !=len(board)-1:
      top_empty=i
      #print(top_empty)
    else:
      if board[i][column-1]==" " and i == len(board)-1:
        top_empty=len(board)-1
      board[top_empty][column-1]=piece
      break

#Function to check if the game board is full
def any_spaces(board):
  empty = False
  for i in board[0]:
    if i == " ":
      empty = True
  return empty

#Function to check the game board for any 4 connected pieces
def check_fours(board, piece):
  #Horizontal fours
  for row in range(len(board)):
    for i in range(len(board[0])-3):
      if board[row][i]== piece and board[row][i+1]== piece and board[row][i+2]== piece and board[row][i+3]== piece:
        return True
  
  #Vertical fours
  for row in range(len(board)-3):
    for i in range(len(board[0])):
      if board[row][i]== piece and board[row+1][i]== piece and board[row+2][i]== piece and board[row+3][i]== piece:
        return True
  
  #Diagonal \ Slope fours
  for row in range(len(board)-3):
    for i in range(len(board[0])-3):
      if board[row][i]== piece and board[row+1][i+1]== piece and board[row+2][i+2]== piece and board[row+3][i+3]== piece:
        return True

  #Diagonal / Slope fours
  for row in range(3,len(board)):
     for i in range(len(board[0])-3):
      if board[row][i]== piece and board[row-1][i+1]== piece and board[row-2][i+2]== piece and board[row-3][i+3]== piece:
        return True
  return False

#Function to check if the game has ended due to a win or draw
def game_over(board):
  return not(any_spaces(board)) or check_fours(board,"X") or check_fours(board,"O")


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
    
    if Turn == "O":
      Turn = "X"
    else:
      Turn = "O"
  print_board(current_board)
  if Winner == "":
    print("It was a tie!")
  else:
    print("The winner was " + Winner + "!")
