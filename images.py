import pygame as pg
from constants import *

#MARIO IMAGE
right_mario_image = pg.image.load("images/Mario.png").convert_alpha()
#MARIO
mario_right = pg.transform.scale(right_mario_image, (MARIO_SIZE, 1856/(896/MARIO_SIZE)))
mario_left = pg.transform.flip(mario_right, True, False)


#GOOMBA IMAGE
goomba_image = pg.image.load("images/Goomba.png").convert_alpha()
#GOOMBA
goomba = pg.transform.scale(goomba_image, (GOOMBA_SIZE, GOOMBA_SIZE))


#COIN IMAGE
coin_image = pg.image.load("images/coin.png").convert_alpha()
#COIN
coin = pg.transform.scale(coin_image, (COIN_SIZE, COIN_SIZE))


#RESTART IMAGE
restart_image = pg.image.load("images/restart.svg").convert_alpha()
#RESTART
restart = pg.transform.scale(restart_image, (RESTART_SIZE, RESTART_SIZE))

#WEAK RESTART IMAGE
weak_restart_image = pg.image.load("images/weak_restart.svg").convert_alpha()
#WEAK RESTART
weak_restart = pg.transform.scale(weak_restart_image, (RESTART_SIZE, RESTART_SIZE))


#SUN IMAGE
sun_image = pg.image.load("images/sun.png").convert_alpha()
#SUN
sun = pg.transform.scale(sun_image, (SUN_SIZE, SUN_SIZE))