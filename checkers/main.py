import pygame

from constants import WIDTH, HEIGHT, SQUARE_SIZE, RED, WHITE
#from checkers.board import Board
from game import Game
from algorithm import minimax

#import everything from constants in init.py so automatically runs it
#application programming interface on top of game so we can use it with ai

#setup pygame display
#set up basic event -  if we pressed mouse or key
#draw chessboard and pieces and logic

FPS = 60 #constants folder is specific to checkers game

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Checkers')

#move pieces using our mouse
def get_row_col_from_mouse(pos): #take pos of mouse and based on position of mouse tell us what row and col we are in
    x, y = pos #tuple of x and y position of mouse and based of square size we can calculate what row and col we're in
    row = y // SQUARE_SIZE #to calc row based on pos and square size
    col = x // SQUARE_SIZE
    return row, col #get row and col from mouse pos 

def main(): # to run game
    #event loop
    run = True
    clock = pygame.time.Clock() #constant frame rate - make sure event loop runs same speed for every computer
    game = Game(WIN)

    #piece = board.get_piece(0,1) #move piece in 0,1 to 4,3
    #board.move(piece, 4,3) #to test move method 

    while run:
        clock.tick(FPS)
        
        if game.turn == WHITE:
            value, new_board = minimax(game.get_board(), 3, WHITE, game)
            game.ai_move(new_board) #ai has moves so let update move and then change turn

        if game.winner() !=None:
            print(game.winner()) #check if they win - print color of winner
            run = False

        for event in pygame.event.get():
            #check if an events have happened at current and then will be in list and see if event is specific time
            if event.type == pygame.QUIT:
                run = False #ends while lopp

            if event.type == pygame.MOUSEBUTTONDOWN:
                # when we press mouse down, we get row and col and select piece and move piece to where we want to move
                pos = pygame.mouse.get_pos() #get mouse position
                row,col = get_row_col_from_mouse(pos)
                #get piece associated w this
                #piece = board.get_piece(row,col) 
                #board.move(piece, 4,3)

                if game.turn == RED: #only let us select red ones - white ones are AI
                    game.select(row,col)

        #board.draw(WIN)
        #pygame.display.update() #manually update drawing - see hte one u draw second

        game.update()

        #draw checkerboard on display and set classes that represnt what we draw on screen


    pygame.quit()

main() #call main function from outside


'''
AI MINIMAX ALGORITHM

- checkers has a lotta potential moves
- high degree of complexity
- amount of possible moves ai can make in curren position
- eight potential moves
- can look at all moves and see which is best - highest score - rated the same
- thats what we would do if we only looked one move ahead - make king piece
- make a lot of captures that don't make sense
- rather than just considering all the moves it could make, it considers the outcome of all its moves, consider what other player would do
- make sure don't capture to just get captured back or get double jumped - bad move
- minimax algorithm assumes opponent will make the best possible move that it can - consider every single possible move and for each each possible move, consider every single move the opponent could play against us
- we want to maximize or minimize score
- every single position of board is given a score (score = no of green - no of red) so green wants to maximize the score and red wants to minimize score
- green will play a move to maximize score and red will play to minimize score
- derive best possible move - combination of best move for us and worst move for us based onf what red is gonna do


1. DECISION TREE - how algorithm works and how it searches thru potentila options for moves it shoukd make
- root node - current position we're in (score for this position doesnt matter)
- whats the best score i can get based on what move i make from here
- what are potential moves from this posiiton (certian no of moves)
- after green moves, red has potential to move from each position we potentiall move to
- each of these moves now have a new position where the piece wher we move will be changed, from there the board will be given some score
- from there red can move too
- red's potential moves
- continute tree to how many moves ahead we want to look
- green move - red move alternating and considering where Ai and other person might go
- we reach dpth we are satisfied with, then we evaluate all the positions by which score we get from each score
- assume red will take minimum - what will favor it te most
- red makes move that has lowest value
- we've evaluated ll the positions red could do based on moves Ai could make
- based on any moves, these are scores that will happen, so we pick move that gives us maximum possible move
- red may or may not go where we thought it would go, so we consider again all the moved red could make based on all those moves and choose the best possible moves for us based on red's response move options
- makes assumption that red makes the best possible move it can from any position (it may not do this though)
- can do it to infinity depth - makes its exponentially larger -lot of computations 
- we'll be considering 3 moves ahead

2. ALPHA-BETA PRUNING - to optimize this
- removing potential paths that we know wouldn't be any good

'''