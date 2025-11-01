import pygame
#select piece and move to valid square and whats a valid square and how to remove piece when we move over it
#handling game, whos turn did we select a piece, where can we move - drawing etc
from board import Board
from constants import RED, WHITE, BLUE, SQUARE_SIZE

#to let us interface with board and pieces - dont want main loop to be associated with how game operates - game operates with 2 computers - not linked directly to us pressing buttons - game exposes buttons we can use but isnt dependent on fact that 2 human players are playing
class Game: 
    def __init__(self,win): #window we want to draw game on 
        self._init() #create board
        self.win = win

    def update(self):
        self.board.draw(self.win)
        self.draw_valid_moves(self.valid_moves)
        pygame.display.update()
        
    def _init(self): #initializing the game
        self.selected = None
        self.board = Board()
        self.turn = RED
        self.valid_moves = {}

    def winner(self):
        return self.board.winner()

    def reset(self): #dont want the user to initialize the game again when they want to reset the game
        self._init()

    def select(self, row, col): #when you select smth you will call select method 
        if self.selected:
            result = self._move(row,col)
            if not result:
                self.selected = None
                self.select(row,col)

        piece = self.board.get_piece(row, col)
        if piece != 0 and piece.color == self.turn:
            self.selected = piece
            self.valid_moves = self.board.get_valid_moves(piece)
            return True
        
        return False

    def _move(self,row, col):
        piece = self.board.get_piece(row, col)
        if self.selected and piece == 0 and (row,col) in self.valid_moves:
            self.board.move(self.selected, row, col) #move the selected piece to the row and column that was passed
            skipped = self.valid_moves[(row,col)] #if we skip over piece we remove the piece  
            if skipped: 
                self.board.remove(skipped) #remove piece
            self.change_turn()
        else:
            return False
        
        return True
    
    def draw_valid_moves(self,moves): 
        for move in moves: #draq circles for all valid moves
            row, col = move #moves are gonna be dictionary - loops thru all keys of dictionary 
            pygame.draw.circle(self.win, BLUE, (col * SQUARE_SIZE + SQUARE_SIZE//2, row * SQUARE_SIZE + SQUARE_SIZE//2),15) #radius is 15

    def change_turn(self):
        self.valid_moves ={} 
        if self.turn == RED: 
            self.turn = WHITE
        else:
            self.turn = RED

    def get_board(self):
        return self.board 
    
    def ai_move(self,board): #when ai makes move, it returns new board to us after move
        self.board = board
        self.change_turn()



    