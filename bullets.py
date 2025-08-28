import pygame as pg
from constants import *

class Bullet(pg.sprite.Sprite):

    # INITIALIZE THE BULLET
    def __init__(self, x, y, direction):
        super().__init__()
        self.width = 10
        self.height = 5
        self.image = pg.Surface((self.width, self.height))
        self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect(center=(x, y))
        self.direction = direction
        self.speed = BULLET_SPEED

    # UPDATE THE POSITION OF THE BULLET 
    def update(self):

        # MOWVING THE BULLET IN THE DIRECTION IT WAS FIRED
        if self.direction == "right":
            self.rect.x += self.speed
        else:
            self.rect.x -= self.speed

        # CHECK IF THE BULLET IS OUT OF SCREEN
        if self.rect.right < 0 or self.rect.left > SCREEN_WIDTH:
            self.kill()