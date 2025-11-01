import pygame

#can change all constants easily

WIDTH, HEIGHT = 800, 800
ROWS, COLS = 8,8
SQUARE_SIZE = WIDTH//COLS

#defining colors
RED = (255,0,0) #rgb
BLACK = (0,0,0)
WHITE = (255,255,255)
BLUE = (0,0,255)
GRAY = (128,128,128)

CROWN = pygame.transform.scale(pygame.image.load('checkerscrown.png'), (44,25)) #make it fit on checkers pieces
