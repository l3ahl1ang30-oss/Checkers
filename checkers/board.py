import pygame
from constants import BLACK, ROWS, RED, SQUARE_SIZE, COLS, WHITE #from smthing in same directory/folder
from piece import Piece


#represent checkers board
#moving and deleting pieces and drawing itself onto screen

class Board:
    def __init__(self):
        #internal representation of the board
        self.board = []
        #make objects that are stores in 2d list inside class
        #8 interial lists and in each list 8 elemtns which are pieces if they are red, white, king etc
        #self.selected_piece = None #says if we've selected a piece yet
        self.red_left = self.white_left = 12 #no of red and white pieces
        self.red_kings = self.white_kings = 0 #both equal to 0
        self.create_board() #automatically create board call func inside init

    def draw_squares(self,win):
        #give surface to draw black and red cubes to give checkerboard pattern
        win.fill(BLACK) #fill window with black
        for row in range(ROWS):
            for col in range(row%2, COLS, 2): #draw checkerboard pattern if row is 0, draw red in column 0 then step by 2 and draw red square in column 2 to then 4, now when row goes to one, draw red in 1, 3, 5 , 7  
                pygame.draw.rect(win, RED,(row*SQUARE_SIZE, col*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE)) #draw rect in win with red then rect argument -  x,ywidth,height

    #add an evaluate method - tell us given state of board whats hte score
    def evaluate(self): #can call evaulate on board object telling us score
        return self.white_left -self.red_left + (self.white_kings * 0.5 - self.red_kings *0.5)#white is Ai
        #incentivise ai to try to become king if it can
    
    #return to all pieces of certain color - check all moves possible color can make - check which pieces of hte board are that color and then their possible moves
    def get_all_pieces(self,color):
        #loop thru all pieces and return the ones that are that color
        pieces = []
        for row in self.board: #2d array, internal representation of the array, piece object or 0
            for piece in row: # for each row loop thru all piece
                if piece !=0 and piece.color ==color:
                    pieces.append(piece)
        return pieces

    def move(self,piece,row,col): #to move piece we have to delete piece from where it is and change position
        #move the piece within list and then change the piece itself
        self.board[piece.row][piece.col],self.board[row][col] = self.board[row][col], self.board[piece.row][piece.col] #swap positions in list - the piece in position a dn the piece in position we want to move to, we swap their values - dont need to make temp variable
        piece.move(row,col) #when we move piece, we move it to row, col

        #check if we've moved to position where we become king - last or first row
        #check if the row col we move to is position that should make us a king, then we make piece a king

        if row == ROWS -1 or row ==0:
            piece.make_king() #make piece king - hten update red or white kings - if we move to 0 or 7th row, have to move into position so only opponent can become king, not home players in row 0 or 7
            if piece.color == WHITE:
                self.white_kings += 1 #update by incrementing no of white kings
            else:
                self.red_kings +=1

    #need to pass piece object to move function so it can move it - write method to get piece
    def get_piece(self,row,col):
        #u give board object a row and col and it gives u a piece back
        return self.board[row][col]

    def create_board(self):
        #create internal representation of board and add pieces to board
        #create white and red pieces (4 in each row then staggering)
        for row in range(ROWS):
            self.board.append([]) # have interor list for each row 
            for col in range(COLS):
                if col % 2 == ((row + 1) %2): #if the current column we're on is divisible by 2 and is equal to row +1, then we draw red or white cube - row is 0, row+1 mod 2 is 1, and col mod 2 is not equal and first square doesnt have checker - column mod 1, increment row (only draw on even columns then odd columns on next row)
                    if row <3: #coz 0,1,2 are first 3 rows where we draw white pieces in 
                        self.board[row].append(Piece(row,col,WHITE))
                    elif row > 4: #5,6,7
                        self.board[row].append(Piece(row, col,RED))
                    else: #nothing in rows 3 and 4 (add 0 instead)
                        self.board[row].append(0) #blank piece - can see which row and column each piece is in

                else: 
                    self.board[row].append(0)

    def draw(self,win): #draw all pieces and squares
        self.draw_squares(win)
        for row in range(ROWS): #loop through all pieces
            for col in range(COLS):
                piece = self.board[row][col] #loop thru board
                if piece != 0: #if piece is 0 we dont draw anything
                    piece.draw(win) #draw piece on window
    
    def remove(self,pieces): #loop thru pieces and remove ones we need to
        for piece in pieces:
            self.board[piece.row][piece.col] = 0 #removes them
            if piece != 0:
                if piece.color == RED:
                    self.red_left -=1
                else: 
                    self.white_left -=1

    def winner(self): #color that won if they won
        if self.red_left <=0:
            return WHITE
        elif self.white_left <=0:
            return RED
        
        return None

    def get_valid_moves(self, piece):
        moves = {}
        left = piece.col -1
        right = piece.col + 1
        row = piece.row

        if piece.color ==RED or piece.king:
            moves.update(self._traverse_left(row -1, max(row-3,-1),-1,piece.color, left))
            moves.update(self._traverse_right(row -1, max(row-3,-1),-1,piece.color, right))

        if piece.color ==WHITE or piece.king:
            moves.update(self._traverse_left(row +1, min(row+3, ROWS),1,piece.color, left))
            moves.update(self._traverse_right(row +1, min(row+3, ROWS),1,piece.color, right))

        return moves
    def _traverse_left(self, start, stop, step, color, left, skipped = []):
        moves = {}
        last = []
        for r in range(start, stop, step):
            if left < 0: #no longer within range of the board
                break
            
            current = self.board[r][left]
            if current == 0:#found empty square
                if skipped and not last:#skipped and found a empty square
                    break
                elif skipped:
                    moves[(r,left)] = last + skipped #double jump situation
                else: 
                    moves[(r,left)] = last

                if last:
                    if step ==-1:
                        row = max (r-3,0)
                    else: 
                        row = min(r+3, ROWS)
                    
                    moves.update(self._traverse_left(r+step, row, step, color, left-1, skipped = last))
                    moves.update(self._traverse_right(r+step, row, step, color, left+1, skipped = last))
                break
            elif current.color == color:#not found empty square and the color is our piece then we cannot move it
                break
            else:
                last = [current] #we could move over the piece assuming there is an empty space next.

            left-=1
        return moves
    def _traverse_right(self,start, stop, step, color, right, skipped = []):
        moves = {}
        last = []
        for r in range(start, stop, step):
            if right >= COLS: #no longer within range of the board
                break
            
            current = self.board[r][right]
            if current == 0:#found empty square
                if skipped and not last:#skipped and found a empty square
                    break
                elif skipped:
                    moves[(r,right)] = last + skipped #double jump situation
                else: 
                    moves[(r,right)] = last

                if last:
                    if step ==-1:
                        row = max (r-3,0)
                    else: 
                        row = min(r+3, ROWS)
                    
                    moves.update(self._traverse_left(r+step, row, step, color, right-1, skipped = last))
                    moves.update(self._traverse_right(r+step, row, step, color, right+1, skipped = last))
                break #indent same as if statement
            elif current.color == color:#not found empty square and the color is our piece then we cannot move it
                break
            else:
                last = [current] #we could move over the piece assuming there is an empty space next.

            right+=1
        return moves