import pygame as pg
from constants import *
from images import restart, weak_restart

class Button:
  # INITIALIZE THE BUTTON
  def __init__(self, x, y, hover):
    self.width = 40
    self.height = 40
    self.rect = pg.Rect(x, y, self.width, self.height)
    self.hover = hover

  # DRAW THE BUTTON
  def draw(self, screen, hover):

    # DRAW THE BUTTON BASED ON HOVER STATE
    if hover:
      screen.blit(weak_restart, (self.rect.x, self.rect.y))
    else:
      screen.blit(restart, (self.rect.x, self.rect.y))

