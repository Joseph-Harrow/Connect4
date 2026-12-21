from .Evaluators import *
from .Script import *
from .Minimax import *
import json
import math

#Function to play 2*loops number of games with two different evaluators with equal depth and return the number of wins for each
def two_eval_sim(eval1, eval2, loops, depth=4, **kwargs):    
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
    if Eval1Args != None:
        Eval1String = f"{eval1.__name__} with {Eval1Args}"
    else:
        Eval1String = eval1.__name__
    if Eval2Args != None:
        Eval2String = f"{eval2.__name__} with {Eval2Args}"
    else:
        Eval2String = eval2.__name__
    if Eval1String == Eval2String:
        Eval2String = "(2) " + Eval2String

    return {Eval1String: Eval1win,Eval2String: Eval2win,"Ties": ties}


#Get results dictionary from string in file
def getResultsDict(filename):
    with open(filename, "r") as f:
        raw_dict = f.read()
        if raw_dict == "":
            raw_dict = "{}"
        raw_dict = raw_dict.replace("'", '"')
        resultsdict = json.loads(raw_dict)

    return resultsdict

#Get win to loss ratio dictionary from results dictionary
def getWinRatios(resultsdict):
    total_ratios = {}
    for key, value in resultsdict.items():
        if value[1]!=0:
            total_ratios[key] = value[0]/value[1]
        else:
            total_ratios[key]=math.inf
    return total_ratios


#Function to run two_eval_sim comparing test evaluator Eval1 to base evaluator Eval2 for a range of factor values (for Eval1) between startVal and EndVal for 2*loops simulations
#Boolean Decimal turns on subdivisions of 0.1 between startVal and EndVal
#filename is RELATIVE TO THIS FILE
#Appends the results to the existing data in filename
def modelSims(startVal, EndVal, decimal, loops, filename, Eval1, Eval2, depth, **kwargs):
    resultsdict = getResultsDict(filename)
    print(resultsdict)
    #Get kwargs and name string for Eval2
    Annotate = kwargs.get("Annotate")
    Eval2Args = kwargs.get("Eval2Args")
    if Eval2Args == None:
        BaseEval2String = Eval2.__name__
    else:
        BaseEval2String = f"{Eval2.__name__} with {Eval2Args}"  
    #Scale values to iterate between for Decimal
    if decimal:
        startVal *= 10
        EndVal *= 10
    win_results = {}
    for i in range(startVal,EndVal+1):
        #Scale factor for Decimal
        if decimal:
            factor = i/10
            if factor.is_integer():
                factor = int(factor)
        else:
            factor = i
        #Assign Eval1 name string, and Eval2 name string if comparing the exact same evaluator and factor
        Eval1String = f"{Eval1.__name__} with {factor}"
        if Eval1String == BaseEval2String:
            Eval2String = "(2) " + BaseEval2String
        else:
            Eval2String = BaseEval2String
        #Run sims
        sim_output = two_eval_sim(Eval1,Eval2,loops,depth,Annotate=Annotate,Eval1Args=factor, Eval2Args=Eval2Args)
        combine_wins = sim_output[Eval1String]
        streak_wins =  sim_output[Eval2String]
        ties = sim_output["Ties"]
        #Update resultsdict, adding if empty
        if Eval1String in resultsdict:
            resultsdict[Eval1String][0]+=combine_wins
            resultsdict[Eval1String][1]+=streak_wins
            resultsdict[Eval1String][2]+=ties
        else:
            resultsdict[Eval1String] = [combine_wins,streak_wins,ties]
        win_results[Eval1String] = [combine_wins,streak_wins,ties]
        #Show current result
        print(f"Simulated with Factor={factor}")
        print(win_results[Eval1String])
    #Show total results
    print(win_results)
    print(resultsdict)
    total_ratios = getWinRatios(resultsdict)
    print(total_ratios)
    #Write all to file
    with open(filename, "w") as f:
        f.write(str(resultsdict))