import pygame
from constants import RED, WHITE, GRAY, SQUARE_SIZE, CROWN


class Piece:
    PADDING =15
    OUTLINE =2

    def __init__(self, row, col, color): #when u make pieve need to know its row column and color
        self.row = row
        self.col = col
        self.color = color
        self.king = False #king piece can jump backwards
        #need to pick direction for each piece positive or negative
        #if we are white at top, we move down which is positive in pygame
        #red moves up which is negative in pygame
        self.direction = 1
        
        self.x = 0
        self.y = 0
        self.calc_pos() #need to do it a few diff times if we change row and column - method to do it for us

    def calc_pos(self): #calculate x and y position based on row and coloumn we are, the squaresize can be mutlplied by row and colum
        self.x = SQUARE_SIZE * self.col + SQUARE_SIZE //2 #to be in the middle of square when talking abt x and y position - circular pieces are drawn from center
        self.y = SQUARE_SIZE * self.row + SQUARE_SIZE//2

    def make_king(self):
        self.king = True #make this piece king


    def draw(self, win): #draw actual piece
        radius = SQUARE_SIZE//2 -self.PADDING #not diamter - so divided by 2
        pygame.draw.circle(win,GRAY,(self.x,self.y),radius + self.OUTLINE) #draw outline (change color and radius) - outline will be two pixels out actual radius - slightly larger circle (and draw smaller circle insisde it so it looks like border)
        pygame.draw.circle(win,self.color,(self.x,self.y),radius) #draw circle x,y position and radius - how much padding we want between edge of square and circle
        if self.king:
            #draw crown in middle
            win.blit(CROWN,(self.x - CROWN.get_width()//2, self.y - CROWN.get_height()//2)) #put image or surface onot screen directly onto display x,y position - x and y pos in middle of square where we draw crown, but crown will be moved to right since x,y is top left ( draw to left and up to be equidistant from left and right of circle) (get width and subtract half of that to figure starting x position)
    
    def move(self,row,col):
        self.row = row #update to new row
        self.col = col #update to new col
        self.calc_pos() #the x y position, recalcualte when we change row and col

    def __repr__(self): #internal representation of object - if we print it it shows us this
        return str(self.color) #had to be string - turn color into string
    
    #figure out valid moves for each piece and what happens for king
    #way to move pieces and delete pieces