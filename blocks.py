import pygame as pg
from constants import *

class Block(pg.sprite.Sprite):

    # INITIALIZE THE BLOCK
    def __init__(self, x, y):
        super().__init__()
        self.width = 40
        self.height = 10
        self.rect = pg.Rect(x-20, y-5, self.width, self.height)
        self.lifes = 3
        

    #CHECK IF THE BLOCK CAN BE PLACED
    def can_place(self, blocks, player, hover):
        place = True

        # COLLISION WITH OTHER BLOCKS
        if len(blocks) > 0:
            for block in blocks:
                if self.rect.colliderect(block.rect):
                    place = False
                    break
        
        # CANNOT PLACE BLOCK IF MOUS IS HOVERING OVER BUTTON
        if hover == True:
            place = False

        # CANNOT PLACE BLOCK ON PLAYER
        player.rect = pg.Rect(player.rect.x, player.rect.y, player.width, player.height)
        if player.rect.colliderect(self.rect):
            place = False
            
        return place


    # DRAW THE BLOCK
    def draw(self, screen, player):

        # CHANGE COLOR BASED ON LIFES
        if self.lifes == 3:
            self.color = BLUE
        elif self.lifes == 2:
            self.color = ORANGE
        elif self.lifes == 1:
            self.color = RED
        elif self.lifes == 0:
            self.kill()
            player.on_block = None

        # DRAW THE BLOCK ON THE SCREEN
        pg.draw.rect(screen, self.color, self.rect)