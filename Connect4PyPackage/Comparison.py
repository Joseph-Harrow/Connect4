from .Evaluators import *
from .Script import *
from .Minimax import *

#Function to play 2*loops number of games with two different evaluators with equal depth and return the number of wins for each
def two_eval_sim(eval1,eval2,loops,depth=4,**kwargs):    
    Eval1win = 0
    Eval2win = 0
    ties = 0
    Annotate = kwargs.get("Annotate")
    Eval1Args =kwargs.get("Eval1Args")
    Eval2Args = kwargs.get("Eval2Args")
    if Annotate:
        print("Starting tests...")
    for i in range(2):
        if i == 0:
            firsteval = eval1
            secondeval = eval2
            firstevalargs = Eval1Args 
            secondevalargs = Eval2Args
        else:
            if Annotate:
                print("Switching starting evaluator...")
            firsteval = eval2
            secondeval = eval1
            firstevalargs = Eval2Args 
            secondevalargs = Eval1Args
        for k in range(0,loops):
            my_board = [[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "]]
            while not game_over(my_board):
                #The "X" player finds their best move.
                result = minimax(my_board, True, depth, -float("Inf"), float("Inf"), firsteval, firstevalargs)
                add_piece(my_board,"X", result[1])

                if not game_over(my_board):
                    #The "O" player finds their best move
                    result = minimax(my_board, False, depth, -float("Inf"), float("Inf"), secondeval, secondevalargs)
                    add_piece(my_board,"O", result[1])
            #print_board(my_board)
            if check_fours(my_board, "X"):
                if i == 0:
                    Eval1win+=1
                else:
                    Eval2win+=1
            elif check_fours(my_board, "O"):
                if i == 0:
                    Eval2win+=1
                else:
                    Eval1win+=1
            else:
                ties += 1
            if Annotate and k == round(loops/2):
                if i == 0:
                    print('~25% done')
                else:
                    print('~75% done')
    if Eval1Args != None and Eval2Args != None:
        return {f"{eval1.__name__} with {Eval1Args}": Eval1win,f"{eval2.__name__} with {Eval2Args}": Eval2win,"Ties": ties}
    if Eval1Args == None and Eval2Args != None:
        return {eval1.__name__: Eval1win,f"{eval2.__name__} with {Eval2Args}": Eval2win,"Ties": ties}
    if Eval1Args != None and Eval2Args == None:
        return {f"{eval1.__name__} with {Eval1Args}": Eval1win,eval2.__name__: Eval2win,"Ties": ties}
    if Eval1Args == None and Eval2Args == None:
        return {eval1.__name__: Eval1win,eval2.__name__: Eval2win,"Ties": ties}