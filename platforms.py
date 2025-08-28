import pygame as pg
from constants import *
import math

class Platform(pg.sprite.Sprite):
    
    # INITIALIZE THE PLATFORM
    def __init__(self, center_x, center_y, radius_x, radius_y):
        super().__init__()
        self.width = 100
        self.height = 15
        self.rect = pg.Rect(0, 0, self.width, self.height)
        self.color = (50, 50, 50)
        self.center = pg.Vector2(center_x, center_y)
        self.radius_x = radius_x
        self.radius_y = radius_y
        self.angle = 0
        self.speed = PLATFORM_SPEED

        self.path_color = (115, 115, 115)
        self.path_width = 1
        self.delta = pg.Vector2(0, 0)


    # RESET THE PLATFORM POSITION
    def reset(self):
        self.angle = 0
        self.delta = pg.Vector2(0, 0)
        self.speed = 0.01


    # MOVE THE PLATFORM ALONG AN ELLIPTICAL PATH
    def update(self):

        # SAVE THE OLD POSITION
        old_pos = self.rect.center

        # UPDATE THE ANGLE AND KEEP IT WITHIN 0-2 RADIENS
        self.angle += self.speed
        if self.angle > math.tau:
            self.angle -= math.tau

        # UPDATE THE RECTANGLE POSITION
        self.rect.centerx = self.center.x + self.radius_x * math.cos(self.angle)
        self.rect.centery = self.center.y + self.radius_y * math.sin(self.angle)

        # SAVE MOVEMENT VECTOR
        self.delta = pg.Vector2(self.rect.centerx - old_pos[0], self.rect.centery - old_pos[1])
  

    # DRAW THE PLATFORM AND ITS PATH
    def draw(self, screen):

        # DRAW THE PATH
        pg.draw.ellipse(screen, self.path_color, pg.Rect(self.center.x - self.radius_x, self.center.y - self.radius_y, self.radius_x * 2, self.radius_y * 2), self.path_width)

        # DRAW THE PLATFORM
        pg.draw.rect(screen, self.color, self.rect)
