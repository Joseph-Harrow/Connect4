let current_board = [[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "]]
let current_color = "red"
let current_piece = "X"
let current_mode = "onePlayer"
let active_game = true

//Create the circlular slots on the game board
function AddSlots(event){
    for (i=0;i<42;i++){
        let newSlot = document.createElement("section")
        newSlot.className = "key"
        newSlot.id = "slot"+i
        document.getElementsByClassName("gameBase")[0].appendChild(newSlot);
    }
}

//Create the 7 input buttons
function AddButtons(event){
    for (i=1;i<8;i++){
        let newSlot = document.createElement("section")
        newSlot.className = "key"
        newSlot.id = "Button"+i
        newSlot.innerHTML = i
        notePress(newSlot)
        document.getElementsByClassName("buttonBase")[0].appendChild(newSlot);
    }
}

window.addEventListener("load", AddSlots)
window.addEventListener("load", AddButtons)
document.getElementById("startGame").addEventListener("click",gameStart)
document.getElementsByClassName("TextBase")[0].addEventListener("click",gameReset)

//Add click indicator color change on buttons
function keyPlay(event){
  event.target.style.backgroundColor = "lightgray"
}
function keyReturn(event){
  event.target.style.backgroundColor = ""
}

function notePress(note){
  note.onmousedown = keyPlay;
  note.onmouseup = keyReturn;
  note.onclick = () => progressGame(current_board,Number(note.innerHTML));
}


//Function to reset the game status, both the game board and inner variables.
function gameReset(){
  if (active_game===false){
    for (i=0;i<42;i++){
      document.getElementById("slot"+i).style.backgroundColor = "white"
    }
    current_board = [[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "],[" "," "," "," "," "," "," "]]
    current_piece = "X"
    document.getElementById("Message").innerHTML="Welcome to Connect 4! It is <a style='color: red;'>Red</a>'s turn."
    active_game=true
  }
}

//Function to start/restart a game
function gameStart(){
  active_game=false
  gameReset()
  current_mode = document.querySelector('input[name="drone"]:checked').value;
  document.getElementsByClassName("gameBase")[0].style.visibility = "visible"
  document.getElementsByClassName("buttonBase")[0].style.visibility = "visible"
  document.getElementsByClassName("TextBase")[0].style.visibility = "visible"
}

//Function to add a random piece to the board by the computer opponent
function addComputerPiece(board){
  let pieceAdded = false;
  let randCol = 0
  while (!pieceAdded){
    randCol = Math.floor(Math.random()*7)+1
    if (validColumn(board, randCol)===true){
      add_piece(board, "O", randCol,true)
      pieceAdded = true
    } 
  }
}

//Function that tries to progress the game one state upon button press
function progressGameTwoPlayer(board){
  //If piece added, check for end of game after
  if (check_fours(board, current_piece)){
    document.getElementById("Message").innerHTML= "<a style='color:"+pieceColor(current_piece)+";'>"+pieceColor(current_piece)[0].toUpperCase() + pieceColor(current_piece).slice(1)+"</a> has won! Click here to reset."
    active_game = false
  } else if (any_spaces(board)===false){
    document.getElementById("Message").innerHTML="It's a tie! Click here to reset."
    active_game = false
  } else{
    if (current_piece === "X"){
      current_piece = "O"
    } else{
      current_piece = "X"
    }
    document.getElementById("Message").innerHTML= "It is now <a style='color:"+pieceColor(current_piece)+";'>"+pieceColor(current_piece)[0].toUpperCase() + pieceColor(current_piece).slice(1)+"</a>'s turn."
}
}

//Function to progress the game state by one player input for one player game
function progressGameOnePlayer(board){
  //If piece added, check for end of game after
  if (check_fours(board, current_piece)){
    document.getElementById("Message").innerHTML= "<a style='color:"+pieceColor(current_piece)+";'>"+pieceColor(current_piece)[0].toUpperCase() + pieceColor(current_piece).slice(1)+"</a> has won! Click here to reset."
    active_game = false
  } else if (any_spaces(board)===false){
    document.getElementById("Message").innerHTML="It's a tie! Click here to reset."
    active_game = false
  }
  if (active_game){
    //If game not over, add Computer's piece and check for end of game after
    let computer_move = minimax(board, false, 3, -Infinity, Infinity)
    add_piece(current_board, "O", computer_move[1],true)
    if (check_fours(board, "O")){
      document.getElementById("Message").innerHTML= "<a style='color:"+pieceColor("O")+";'>"+pieceColor("O")[0].toUpperCase() + pieceColor("O").slice(1)+"</a> has won! Click here to reset."
      active_game = false
    } else if (any_spaces(board)===false){
      document.getElementById("Message").innerHTML="It's a tie! Click here to reset."
      active_game = false
    }
    //Prompt players next move
    if (active_game){
      document.getElementById("Message").innerHTML= "It is now <a style='color:"+pieceColor(current_piece)+";'>"+pieceColor(current_piece)[0].toUpperCase() + pieceColor(current_piece).slice(1)+"</a>'s turn."
    }
  }
  
  
}

//Function to progress the game state for a player input, depending on the current game type
function progressGame(board,column){
  //Check currently active game
  if (active_game===false){
    return
  }
   //If valid, add piece, if not valid, give prompt and break
  if (validColumn(board, column)===false){
    document.getElementById("Message").innerHTML="Invalid column! Select a column with empty space for <a style='color:"+pieceColor(current_piece)+";'>" +pieceColor(current_piece)[0].toUpperCase() + pieceColor(current_piece).slice(1)+"</a>."
    return
  } else{
    add_piece(board, current_piece, column,true)
  }
  if (current_mode==="onePlayer"){
    progressGameOnePlayer(board)
  } else if (current_mode==="twoPlayer"){
    progressGameTwoPlayer(board)
  }
  
}