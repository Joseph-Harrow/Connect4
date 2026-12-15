from Script import *

#Basic evaluator that adds vertical streaks of two 
def vertical_twos(board, *args):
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
    
#Basic evaluator that adds streaks of 2 (Note: Streaks counted twice, streaks of three counted four times!)
def streak_twos(board, *args):
    x_three_streak = 0
    o_three_streak = 0
        #Horizontal threes
    for row in range(len(board)):
        for i in range(len(board[0])-2):
            if board[row][i]== "X" and board[row][i+1]== "X" and board[row][i+2]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row][i+1]== "O" and board[row][i+2]== "O":
                o_three_streak +=1
    #Vertical threes
    for row in range(len(board)-2):
        for i in range(len(board[0])):
            if board[row][i]== "X" and board[row+1][i]== "X" and board[row+2][i]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row+1][i]== "O" and board[row+2][i]== "O":
                o_three_streak +=1
    #Diagonal \ Slope threes
    for row in range(len(board)-2):
        for i in range(len(board[0])-2):
            if board[row][i]== "X" and board[row+1][i+1]== "X" and board[row+2][i+2]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row+1][i+1]== "O" and board[row+2][i+2]== "O":
                o_three_streak +=1

    #Diagonal / Slope threes
    for row in range(2,len(board)):
        for i in range(len(board[0])-2):
            if board[row][i]== "X" and board[row-1][i+1]== "X" and board[row-2][i+2]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row-1][i+1]== "O" and board[row-2][i+2]== "O":
                o_three_streak +=1
    return x_three_streak-o_three_streak
    
#Basic evaluator that adds streaks of 3 (Note: Streaks counted twice from each end)
def streak_threes(board, *args):
    x_three_streak = 0
    o_three_streak = 0
        #Horizontal threes
    for row in range(len(board)):
        for i in range(len(board[0])-2):
            if board[row][i]== "X" and board[row][i+1]== "X" and board[row][i+2]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row][i+1]== "O" and board[row][i+2]== "O":
                o_three_streak +=1
    #Vertical threes
    for row in range(len(board)-2):
        for i in range(len(board[0])):
            if board[row][i]== "X" and board[row+1][i]== "X" and board[row+2][i]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row+1][i]== "O" and board[row+2][i]== "O":
                o_three_streak +=1
    #Diagonal \ Slope threes
    for row in range(len(board)-2):
        for i in range(len(board[0])-2):
            if board[row][i]== "X" and board[row+1][i+1]== "X" and board[row+2][i+2]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row+1][i+1]== "O" and board[row+2][i+2]== "O":
                o_three_streak +=1

    #Diagonal / Slope threes
    for row in range(2,len(board)):
        for i in range(len(board[0])-2):
            if board[row][i]== "X" and board[row-1][i+1]== "X" and board[row-2][i+2]== "X":
                x_three_streak +=1
            elif board[row][i]== "O" and board[row-1][i+1]== "O" and board[row-2][i+2]== "O":
                o_three_streak +=1
    return x_three_streak-o_three_streak

#Test evaluator combining the results of streak_twos and streak_threes with a variable factor
def combine_streaks(board,factor):
    return factor*streak_threes(board)+streak_twos(board)