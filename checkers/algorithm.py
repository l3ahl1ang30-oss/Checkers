from copy import deepcopy #copy board bunch of times -make shallow or deep caopy (shallow - refernce to object, deep - copy object itself)
import pygame

RED = (255,0,0)
WHITE = (255,255,255)

#x =[]
#y =deepcopy(x) so modifying x wont modify y

def minimax(position, depth, max_player, game): #current posiiton - board object, pass diff boards to minimaz algorithm and gives best possible board after this that i should move into, depth in no of moves ur looking ahead (recursive call - depth decreases by 1 everytime we call it), max_player - are we minimizing or maximixing value , game object and pass to algorithm to strip what it needs and draw on screen
    #determine depth first
    #only evaluate position when we reach end of tree - if depth is 0, looking at last node
    if depth ==0 or position.winner() != None: #if we've won game dont need to continue evaluating
        #check if someone has won
        return position.evaluate(), position #return current position adn its eval
     
    if max_player: #maximize score else minimiz
        maxEval = float('-inf') #when we check new pos, we determine which best, if we havent checked, then the best we see is negative infiinity and if anything is greater than that, it will be the next best
        best_move = None #store best move we can make
        for move in get_all_moves(position, WHITE, game):
            #function will get all possible moves for current position
            evaluation = minimax(move,depth-1,False,game)[0] #for every move we could potentially make, eval move by calling minimax, if its last branch in tree itll give eval, bubble up and goes up
            maxEval = max(maxEval,evaluation)
            if maxEval == evaluation: #if the move we just lookes at is the best mvove rm, lets set that in variable 
                best_move = move #keeps going till we've considered all possible moves
        
        return maxEval, best_move #returns board and value for board, strip of board and just take number - thats why its 0
    else:
        minEval = float('inf') #when we check new pos, we determine which best, if we havent checked, then the best we see is positive infiinity and if anything is less than that, it will be the next best
        best_move = None #store best move we can make
        for move in get_all_moves(position, RED, game):
            #function will get all possible moves for current position
            evaluation = minimax(move,depth-1,True,game)[0] #for every move we could potentially make, eval move by calling minimax, if its last branch in tree itll give eval, bubble up and goes up
            minEval = min(minEval,evaluation)
            if minEval == evaluation: #if the move we just lookes at is the best mvove rm, lets set that in variable 
                best_move = move

        #going back and froth from red, white, red white for the nodes we consider

        return minEval, best_move 

def simulate_move(piece, move, board, game, skip):
    board.move(piece,move[0],move[1]) #move piece - tuple, split it up into 0 amd 1 (row and col)
    if skip: #if we skipped over piece
        board.remove(skip)
    return board

def get_all_moves(board, color, game):
    #get all possible moves from current position for all pieces and add to moves list
    moves =[] #store new board, if we move piece, this is what the new board will look like
    for piece in board.get_all_pieces(color): #loop thru all pieces in board
        #get all pieces of certian color
        valid_moves = board.get_valid_moves(piece)
        for move, skip in valid_moves.items():
            #draw_moves(game,board,piece) #can just see then considering moves
            #loop thru all items in dictionary, items is key value pair (says row col: has list of all pieces we skip if we move to this row or col) - if we move this piece to this positin, we need to skip these pieces
            temp_board = deepcopy(board) #modify board to determine what new board looks like when we move to this positions - make copy of it every single time
            temp_piece = temp_board.get_piece(piece.row,piece.col) #from new board get the piece that is in the same position as this piece would be
            new_board = simulate_move(temp_piece,move,temp_board,game,skip) #take piece, take move we wanna make, take temp board and make that move on it and return to us the new board and store that and put in moves list
            moves.append(new_board) #see which board is best and return that and thats the move we make
    return moves
    
#draw greencircle around piece, draw all valid moved for that piece just so we can visualize
#def draw_moves(game,board,piece):
    valid_moves = board.get_valid_moves(piece)
    board.draw(game.win) #gets all valid moves and draws on game window, gets middle circlem radius, thickness of outside of circle
    pygame.draw.circle(game.win,(0,255,0), (piece.x,piece.y), 50, 5)
    game.draw_valid_moves(valid_moves.keys())
    pygame.display.update()
    pygame.time.delay(100) #0.1 seconds