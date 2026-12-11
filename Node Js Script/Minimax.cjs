const readline = require('readline');
var readlineSync = require('readline-sync');
const connectFour = require('./Script.cjs')

let board = [[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "]];


function shuffleArray(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [array[i], array[j]] = [array[j], array[i]];
    }
}


function evaluate_board(board,depth){
    if(connectFour.check_fours(board, "X")){
        return 10000+depth
    } else if(connectFour.check_fours(board, "O")){
        return -10000-depth
    } else {
        let x_two_streak = 0
        let o_two_streak = 0
        for(let row = 0;row<board.length-1;row++){
            for(let col = 0;col<board[0].length;col++){
                if(board[row][col]==="X" && board[row+1][col]==="X"){
                    x_two_streak += 1
                } else if (board[row][col]==="O" && board[row+1][col]==="O"){
                    o_two_streak += 1
                }
            }
        }
        return x_two_streak-o_two_streak
    }
}

function minimax(input_board, is_maximizing, depth, alpha, beta){
    if(connectFour.game_over(input_board) || depth == 0){
        return [evaluate_board(input_board,depth), ""]
    }
    var best_move = ""
    if(is_maximizing){
        var best_value = -Infinity
        var symbol = "X"
    } else {
        var best_value = Infinity
        var symbol = "O"
    }
    var moves = connectFour.validMoves(input_board)
    shuffleArray(moves)
    best_move = moves[0]
    for(let move of moves){
        var new_board = JSON.parse(JSON.stringify(input_board))
        connectFour.add_piece(new_board,symbol,move)
        var hypothetical_value = minimax(new_board, !is_maximizing, depth - 1,alpha,beta)[0]
        if (is_maximizing == true && hypothetical_value > best_value){
            best_value = hypothetical_value
            alpha = Math.max(alpha, best_value)
            best_move = move
        }
        if (is_maximizing == false && hypothetical_value < best_value){
            best_value = hypothetical_value
            beta = Math.min(beta, best_value)
            best_move = move
        }
        if(alpha >= beta){
            break
        }
    }
    return [best_value, best_move]
}

//Setup function for running a single player game
function play_game(){
    current_board = [[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "]]

    Turn = "X"
    Winner = ""
    while(connectFour.game_over(current_board)===false){
        connectFour.printBoard(current_board)
        let col = readlineSync.question("It is " + Turn + "'s turn, please select a column: \n")
        while (connectFour.validColumn(current_board, col) === false){
            col = readlineSync.question("Please select a valid column: \n")
        }
        connectFour.add_piece(current_board, Turn, col)
        if (connectFour.check_fours(current_board,Turn)){
            Winner=Turn
            break
        }
        let computer_move = minimax(current_board, false, 3, -Infinity, Infinity)
        console.log(computer_move)
        connectFour.add_piece(current_board, "O", computer_move[1])
        if (connectFour.check_fours(current_board,"O")){
            Winner="O"
        }
    }
    connectFour.printBoard(current_board)
    if(Winner==""){
        console.log("It was a tie!")
    } else{
        console.log("The winner was " + Winner + "!")
    }
    process.exit()
}


play_game()
