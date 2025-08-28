import pygame as pg
from constants import *
from images import sun

# DRAW THE GRASS
def draw_grass(screen):
  pg.draw.rect(screen, GREEN, pg.Rect(0, SCREEN_HEIGHT-GRASS_HEIGHT, SCREEN_WIDTH, GRASS_HEIGHT))

# DRAW THE SUN
def draw_sun(screen):
  screen.blit(sun, (SCREEN_WIDTH - 310, 10))