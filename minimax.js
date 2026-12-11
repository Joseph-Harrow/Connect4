//Function to get color from piece name
function pieceColor(piece){
  if (piece==="X"){
    return "red"
  } else{
    return "yellow"
  }
}

//Function to check if a selected column in board array is not full
function validColumn(board, column){
    let valid = true
    if (board[0][column-1] !== " "){
        valid = false
    }
  return valid
}

//Function to get the possible moves on the current board
function validMoves(board){
    let columns = []
    for (let index=1;index<board[0].length+1;index++){
        if(validColumn(board,index)){
            columns.push(index)
        }
    }
    return columns
}

//Function to add piece to lowest empty row of selected column in board array and on game display
function add_piece(board, piece, column, active){
    //Add piece to lowest empty row
    let top_empty=""
    for (let i=0;i<board.length;i++){
        if(board[i][column-1]===" " && i !== board.length-1){
            top_empty=i
        } else{
            if(board[i][column-1]===" " && i === board.length-1){
                top_empty=board.length-1
            }
            board[top_empty][column-1]=piece
            let entry = top_empty*7+column-1
            if (active){
                document.getElementById("slot"+entry).style.backgroundColor = pieceColor(piece)
            }
                
            break
        }   
    }
}

//Function to check if board is completely full
function any_spaces(board){
    let empty = false
    for (let i of board[0]){
        if (i === " "){
            empty = true
        }
    }
    return empty
}

//Function to check the board array for any instances of 4 pieces in a row
function check_fours(board, piece){
    //Horizontal fours
    for (let row = 0;row<board.length;row++){
        for (let i = 0;i<board[0].length-3;i++){
            if (board[row][i]=== piece && board[row][i+1]=== piece && board[row][i+2]=== piece && board[row][i+3]=== piece){
                return true
            }
        }
    }

    //Vertical fours
    for (let row = 0;row<board.length-3;row++){
        for (let i = 0;i<board[0].length;i++){
            if (board[row][i]=== piece && board[row+1][i]=== piece && board[row+2][i]=== piece && board[row+3][i]=== piece){
                return true
            }
        }
    }

    //Diagonal \ fours
    for (let row = 0;row<board.length-3;row++){
        for (let i = 0;i<board[0].length-3;i++){
            if (board[row][i]=== piece && board[row+1][i+1]=== piece && board[row+2][i+2]=== piece && board[row+3][i+3]=== piece){
                return true
            }
        }
    }

    //Diagonal / fours
    for (let row = 3;row<board.length;row++){
        for (let i = 0;i<board[0].length-3;i++){
            if (board[row][i]=== piece && board[row-1][i+1]=== piece && board[row-2][i+2]=== piece && board[row-3][i+3]=== piece){
                return true
            }
        }
    }

    return false
}

//Function to check if game is over by a win or draw
function game_over(board){
    return (any_spaces(board)===false || check_fours(board,"X") || check_fours(board,"O"))
}

//Utility function to shuffle an array
function shuffleArray(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [array[i], array[j]] = [array[j], array[i]];
    }
}

//Function to evaluate a board state, with more positive for a better position for X, more negative for O
function evaluate_board(board,depth){
    if(check_fours(board, "X")){
        return 10000+depth
    } else if(check_fours(board, "O")){
        return -10000-depth
    } else {
        let x_two_streak = 0
        let o_two_streak = 0
        for(let row = 0;row<board.length;row++){
            for(let col = 0;col<board[0].length;col++){
                if(row!=board.length-1){
                    if(board[row][col]==="X" && board[row+1][col]==="X"){
                        x_two_streak += 1
                    } else if (board[row][col]==="O" && board[row+1][col]==="O"){
                        o_two_streak += 1
                    }
                } 
                if(col!=board[0].length-1){
                    if(board[row][col]==="X" && board[row][col+1]==="X"){
                        x_two_streak += 1
                    } else if (board[row][col]==="O" && board[row][col+1]==="O"){
                        o_two_streak += 1
                    }
                }
            }
        }
        return x_two_streak-o_two_streak
    }
}

//Function to run minimax decision making algorithm
function minimax(input_board, is_maximizing, depth, alpha, beta){
    if(game_over(input_board) || depth == 0){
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
    var moves = validMoves(input_board)
    shuffleArray(moves)
    best_move = moves[0]
    for(let move of moves){
        var new_board = JSON.parse(JSON.stringify(input_board))
        add_piece(new_board,symbol,move,false)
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