from .Script import *
import random

#Test evaluator that just returns a random value
def random_eval(board, *args):
  return random.randint(-100, 100)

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
    
#Basic evaluator that adds streaks of 2 (Note: Will not count twos present within streaks of three)
def streak_twos(board, *args):
    x_two_streak = 0
    o_two_streak = 0
    #Horizontal twos
    for row in range(len(board)):
        for i in range(len(board[0])-1):
            if board[row][i]== "X" and board[row][i+1]== "X":
                if i!=len(board[0])-2:
                    if board[row][i+2]!= "X":
                        if i == 0:
                            x_two_streak +=1
                        else:
                            if board[row][i-1] !="X":
                                x_two_streak +=1
                else:
                    if i == 0:
                        x_two_streak +=1
                    else:
                        if board[row][i-1] !="X":
                            x_two_streak +=1
            elif board[row][i]== "O" and board[row][i+1]== "O":
                if i!=len(board[0])-2:
                    if board[row][i+2]!= "O":
                        if i == 0:
                            o_two_streak +=1
                        else:
                            if board[row][i-1] !="O":
                                o_two_streak +=1
                else:
                    if i == 0:
                        o_two_streak +=1
                    else:
                        if board[row][i-1] !="O":
                            o_two_streak +=1

    #Vertical twos
    for row in range(len(board)-1):
        for i in range(len(board[0])):
            if board[row][i]== "X" and board[row+1][i]== "X":
                if row!=len(board)-2:
                    if board[row+2][i]!= "X":
                        if row == 0:
                            x_two_streak +=1
                        else:
                            if board[row-1][i] !="X":
                                x_two_streak +=1
                else:
                    if row == 0:
                        x_two_streak +=1
                    else:
                        if board[row-1][i] !="X":
                            x_two_streak +=1
            elif board[row][i]== "O" and board[row+1][i]== "O":
                if row!=len(board)-2:
                    if board[row+2][i]!= "O":
                        if row == 0:
                            o_two_streak +=1
                        else:
                            if board[row-1][i] !="O":
                                o_two_streak +=1
                else:
                    if row == 0:
                        o_two_streak +=1
                    else:
                        if board[row-1][i] !="O":
                            o_two_streak +=1

    #Diagonal \ Slope twos
    for row in range(len(board)-1):
        for i in range(len(board[0])-1):
            if board[row][i]== "X" and board[row+1][i+1]== "X":
                if row!=len(board)-2 and i!=len(board[0])-2:
                    if board[row+2][i+2]!= "X":
                        if row == 0 or i == 0:
                            x_two_streak +=1
                        else:
                            if board[row-1][i-1] !="X":
                                x_two_streak +=1
                else:
                    if row == 0 or i == 0:
                        x_two_streak +=1
                    else:
                        if board[row-1][i-1] !="X":
                            x_two_streak +=1
            elif board[row][i]== "O" and board[row+1][i+1]== "O":
                if row!=len(board)-2 and i!=len(board[0])-2:
                    if board[row+2][i+2]!= "O":
                        if row == 0 or i == 0:
                            o_two_streak +=1
                        else:
                            if board[row-1][i-1] !="O":
                                o_two_streak +=1
                else:
                    if row == 0 or i == 0:
                        o_two_streak +=1
                    else:
                        if board[row-1][i-1] !="O":
                            o_two_streak +=1

    #Diagonal / Slope threes
    for row in range(1,len(board)):
        for i in range(len(board[0])-1):
            if board[row][i]== "X" and board[row-1][i+1]== "X":
                if row!=1 and i!=len(board[0])-2:
                    if board[row-2][i+2]!= "X":
                        if row == len(board)-1 or i == 0:
                            x_two_streak +=1
                        else:
                            if board[row+1][i-1] !="X":
                                x_two_streak +=1
                else:
                    if row == len(board)-1 or i == 0:
                        x_two_streak +=1
                    else:
                        if board[row+1][i-1] !="X":
                            x_two_streak +=1
            elif board[row][i]== "O" and board[row-1][i+1]== "O":
                if row!=1 and i!=len(board[0])-2:
                    if board[row-2][i+2]!= "O":
                        if row == len(board)-1 or i == 0:
                            o_two_streak +=1
                        else:
                            if board[row+1][i-1] !="O":
                                o_two_streak +=1
                else:
                    if row == len(board)-1 or i == 0:
                        o_two_streak +=1
                    else:
                        if board[row+1][i-1] !="O":
                            o_two_streak +=1
    return x_two_streak-o_two_streak
    
#Basic evaluator that adds streaks of 3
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

#Combination evaluator combining the results of streak_twos and streak_threes with a variable factor
def combine_streaks(board,factor):
    return factor*streak_threes(board)+streak_twos(board)

#Evaluator that checks if possible to make a streak of four in each direction, then adds how many pieces already filled
#Vertical streaks are weighted inversely by verticalweight, as they can be blocked easily
def filled_possible_fours(board, verticalweight):
    x_streaks = count_filled_possible_fours(board, "X",verticalweight)
    o_streaks = count_filled_possible_fours(board, "O",verticalweight)
    return x_streaks - o_streaks

def count_filled_possible_fours(board, symbol,verticalweight):
    count = 0
    for row in range(len(board)):
        for col in range(len(board[0])):
            #down (works differently as can only be completed from above)
            num_in_streak = 0
            if board[row][col]==" ":
                for i in range(1,4):
                    if row + i < len(board):
                        if board[row + i][col] == symbol:
                            num_in_streak += 1
                        else:
                            break
                if row + num_in_streak < 3:
                     num_in_streak = 0
                if verticalweight!=0:
                    count += num_in_streak/verticalweight

            if board[row][col] != symbol:
                continue
            
            # right
            if col < len(board[0]) - 3:
                num_in_streak = 0
                for i in range(4):
                    if board[row][col + i] == symbol:
                        num_in_streak += 1
                    elif board[row][col + i] != " ":
                        num_in_streak = 0
                        break       
                count += num_in_streak
            #left
            if col > 2:
                num_in_streak = 0
                for i in range(4):
                    if board[row][col - i] == symbol:
                        num_in_streak += 1
                    elif board[row][col - i] != " ":
                        num_in_streak = 0
                        break
                count += num_in_streak
            #up-right
            if col < len(board[0]) - 3 and row > 2:
                num_in_streak = 0
                for i in range(4):
                    if board[row - i][col + i] == symbol:
                        num_in_streak += 1
                    elif board[row - i][col + i] != " ":
                        num_in_streak = 0
                        break
                count += num_in_streak
            #down-right
            if col < len(board[0]) - 3 and row < len(board) - 3:
                num_in_streak = 0
                for i in range(4):
                    if board[row + i][col + i] == symbol:
                        num_in_streak += 1
                    elif board[row + i][col + i] != " ":
                        num_in_streak = 0
                        break
                count += num_in_streak
            #down-left
            if col > 2 and row < len(board) - 3:
                num_in_streak = 0
                for i in range(4):
                    if board[row + i][col - i] == symbol:
                        num_in_streak += 1
                    elif board[row + i][col - i] != " ":
                        num_in_streak = 0
                        break
                count += num_in_streak
            #up-left
            if col > 2 and row > 2:
                num_in_streak = 0
                for i in range(4):
                    if board[row - i][col - i]== symbol:
                        num_in_streak += 1
                    elif board[row - i][col - i] != " ":
                        num_in_streak = 0
                        break
                count += num_in_streak
 
    return count


#Potential Improvements: 
#prioritise placing more central pieces (kinda auto for filled_possible_fours)
#Discounting longer games