from images import goomba
import pygame as pg
from constants import *

class Goomba():

    # INITIALIZE THE GOOMBA
    def __init__(self, x, y):
        self.width = 40
        self.height = 40
        self.rect = pg.Rect(x, y, self.width, self.height)
        self.image = goomba
        self.speed = GOOMBA_SPEED
        self.jump_speed = 0
        self.debug_square = False


    # COLLISION DETECTION
    def collide(self, goomba, player):

        # IF CCOLLISION BETWEEN PLAYER AND GOOMBA 
        if goomba.rect.colliderect(player.rect):
            
            # DISTANCE BETWEEN PLAYER AND GOOMBA
            dx = player.rect.centerx - goomba.rect.centerx
            dy = player.rect.centery - goomba.rect.centery

            # CALCULATE THE HALF WIDTHS AND HEIGHTS
            half_widths = (player.rect.width + goomba.rect.width) / 2
            half_heights = (player.rect.height + goomba.rect.height) / 2

            # CALCULATE THE OVERLAP
            overlap_x = half_widths - abs(dx)
            overlap_y = half_heights - abs(dy)

            # FIND THE DIRECTION OF COLLISION
            if overlap_x < overlap_y:
                if dx > 0:
                    direction = "right"
                else:
                    direction = "left"
            else:
                if dy > 0:
                    direction = "bottom"
                else:
                    direction = "top"

            return True, goomba, direction
        return False, None, None
    

    # RESET THE GOOMBA
    def reset(self):
        self.rect.x = SCREEN_WIDTH + self.width
        self.rect.y = 200
        self.jump_speed = 0
        self.speed = GOOMBA_SPEED


    # METHOD TO KILL THE GOOMBA
    def kill(self, player):

        # RESET THE GOOMBA AND GIVE SCORE
        self.reset()
        player.score += 100
    

    # MOVE THE GOOMBA
    def update(self, player, platforms):
        
        # MOVE THE GOOMBA
        self.rect.x -= self.speed
        if self.rect.x < -self.width and player.alive:
            self.rect.x = SCREEN_WIDTH + self.width
            self.rect.y = 200

        # APPLY GRAVITY
        self.jump_speed -= GRAVITY
        self.rect.y -= self.jump_speed

        # CHECK AND HANDLE COLLISION WITH THE GROUND
        if (self.rect.y + self.height >= SCREEN_HEIGHT - GRASS_HEIGHT):
            self.rect.y = SCREEN_HEIGHT - GRASS_HEIGHT - self.height
            self.jump_speed = 0

        # CHECK AND HANDLE COLLISION WITH THE PLAYER
        if player.alive:
    
            # CHECK FOR COLLISION BETWEEN GOOMBA AND PLAYER
            collided, goomba, direction = self.collide(self, player)

            # IF COLLISION OCCURS, AND PLAYER DIES
            if collided and direction in ("left", "right", "bottom"):

                # CHECK WHICH SIDE THE COLLISION OCCURRED
                if player.rect.x < self.rect.x:
                    player.rect.x = self.rect.left - player.width
                else:
                    player.rect.x = self.rect.right

                # FREEZE THE PLAYER, GOOMBA AND PLATFORMS
                self.speed = 0
                player.kill()
                for platform in platforms:
                    platform.speed = 0

            # IF COLLISION OCCURS, AND GOOMBA DIES
            elif collided and direction == "top":

                # MOVE THE PLAYER ON TOP OF THE GOOMBA
                player.rect.y = self.rect.top - player.height

                # REVERSE THE JUMP SPEED
                player.jump_speed = -player.jump_speed

                # KILL THE GOOMBA
                self.kill(player)


    # DRAW THE GOOMBA
    def draw(self, screen):

        # SET COLOR OF DEBUG SQUARE
        color = RED

        # IF DEBUG SQUARE IS ENABLED, DRAW THE RECTANGLE BEHIND THE GOOMBA
        if self.debug_square:
            pg.draw.rect(screen, color, self.rect)
        
        # DRAW THE GOOMBA IMAGE
        screen.blit(self.image, self.rect)