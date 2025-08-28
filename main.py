import pygame as pg
from constants import *

# INITIALIZE PYGAME
pg.init()
clock = pg.time.Clock()
screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)

from player import Player
from background import draw_grass, draw_sun
from overlay import overlay
from blocks import Block
from platforms import Platform
from goomba import Goomba
from button import Button
from pygame.locals import K_ESCAPE, K_t

# CREATE SPRITE GROUPS
bullets = pg.sprite.Group()
blocks = pg.sprite.Group()
platforms = pg.sprite.Group()

# CREATE PLATFORM SPRITES
platforms.add(Platform(center_x=650, center_y=750, radius_x=370, radius_y=70)) #HORIZONTAL PLATFORM
platforms.add(Platform(center_x=1150, center_y=520, radius_x=100, radius_y=200)) #VERTICAL PLATFORM

# CREATE PLAYER AND GOOMBA
player = Player(100, SCREEN_HEIGHT-40)
goomba = Goomba(SCREEN_WIDTH, 200)

# CREATE BUTTON
button = Button(SCREEN_WIDTH - 180, 140, hover=False)


running = True
while running:
    # SET FPS
    clock.tick(FPS)

    # SET BACKGROUND COLOR
    screen.fill(LIGHT_BLUE)

    # CHECK FOR KEY PRESSES
    keys = pg.key.get_pressed()

    # CHECK IF MOUSE IS OVER BUTTON
    hover = False
    x_pos, y_pos = pg.mouse.get_pos()
    if button.rect.collidepoint(x_pos, y_pos):
        hover = True

    # HANDLE EVENTS
    for event in pg.event.get():

        # HANDLE QUIT EVENT
        if (event.type == pg.QUIT) or (keys[K_ESCAPE]):
            running = False

        # HANDLE MOUSE BUTTON DOWN EVENT
        elif event.type == pg.MOUSEBUTTONDOWN:
            x_pos, y_pos = pg.mouse.get_pos()

            # CHECK IF BLOCK CAN BE PLACED
            new_block = Block(x_pos, y_pos)
            if new_block.can_place(blocks, player, hover):
                blocks.add(new_block)
            
            # RESET THE GAME
            if button.rect.collidepoint(x_pos, y_pos):
                blocks.empty()
                bullets.empty()
                player.reset()
                goomba.reset()
                for platform in platforms:
                    platform.reset()

        # HANDLE KEYDOWN EVENTS
        elif event.type == pg.KEYDOWN:
           
           # TOGGLE DEBUG SQUARES
           if event.key == pg.K_t:
                player.debug_square = not player.debug_square
                goomba.debug_square = not goomba.debug_square


    # DRAW GRASS
    draw_grass(screen)

    # DRAW BLOCKS
    for block in blocks:
      block.draw(screen, player)

    # UPDATE AND DRAW PLATFORMS
    platforms.update()
    for platform in platforms:
        platform.draw(screen)

    # UPDATE AND DRAW GOOMBA
    goomba.update(player, platforms)
    goomba.draw(screen)

    # UPDATE AND DRAW BULLETS
    bullets.update()
    bullets.draw(screen)

    # UPDATE AND DRAW PLAYER
    if player.alive:
        player.update(blocks, platforms, bullets, goomba)
    player.draw(screen)
    
    # DRAW OVERLAY
    overlay(screen, clock.get_fps(), player)

    # DRAW SUN
    draw_sun(screen)
    
    # DRAW BUTTON
    button.draw(screen, hover)

    # DISPLAY THE SCREEN
    pg.display.update()

# QUIT PYGAME
pg.quit()