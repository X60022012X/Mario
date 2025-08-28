import pygame as pg
from constants import *
from pygame.locals import (K_UP, K_LEFT, K_RIGHT, K_SPACE)
from bullets import Bullet
from images import mario_left, mario_right


class Player:
    
    # INITIALIZE THE PLAYER
    def __init__(self, x, y):
        # SIZE AND POSITION OF THE PLAYER
        self.width = 40
        self.height = 82
        self.rect = pg.Rect(x, y, self.width, self.height)

        # IMAGES FOR THE PLAYER
        self.mario_left = mario_left
        self.mario_right = mario_right

        # INITIALIZE PLAYER PROPERTIES
        self.gravity = GRAVITY
        self.jump_power = JUMP_POWER
        self.jump_speed = 0
        self.horizontal_speed = PLAYER_SPEED

        # DEBUGGING SQUARE
        self.debug_square = False

        # LOCKED PLATFORM AND BLOCK
        self.lock_platform = None
        self.on_block = None

        # PLAYER ALIVE STATUS AND SCORE
        self.alive = True
        self.score = 0

        # FACING DIRECTION
        self.facing = "right"

        # SHOOTING PROPERTIES
        self.shoot_cooldown = 0
        self.cooldown_time = 5

    
    # COLLISION DETECTION BETWEEN PLAYER AND ITEMS
    def collide(self, items, player):

        # LOOP THROUGH ALL ITEMS
        for item in items:

            # IF COLLISION BETWEEN PLAYER AND ITEM
            if item.rect.colliderect(player.rect):

                # DISTANCE BETWEEN PLAYER AND ITEM
                dx = player.rect.centerx - item.rect.centerx
                dy = player.rect.centery - item.rect.centery

                # CALCULATE THE HALF WIDTHS AND HEIGHTS
                half_widths = (player.rect.width + item.rect.width) / 2
                half_heights = (player.rect.height + item.rect.height) / 2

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

                return True, item, direction
        return False, None, None


    # COLLISION DETECTION WITH BLOCKS AND PLATFORMS
    def collisions(self, blocks, platforms, keys):

         # COLLISION BOTTOM SCREEN
        if (self.rect.y + self.height >= SCREEN_HEIGHT - GRASS_HEIGHT):
            self.rect.y = SCREEN_HEIGHT - GRASS_HEIGHT - self.height
            self.jump_speed = 0
            if keys[K_UP]:
                self.jump_speed = self.jump_power

        # COLLISION TOP SCREEN
        if (self.rect.y <= 0):
            self.jump_speed = 0
            self.rect.y = 0

        # CHECK FOR COLLISION WITH BLOCKS AND PLATFORMS
        collided_block, block, dir_block = self.collide(blocks, self)
        collided_plat, platform, dir_plat = self.collide(platforms, self)

        # LEFT COLLISION
        if (collided_block and dir_block == "left") or (collided_plat and dir_plat == "left"):
            if collided_block:
                self.rect.x = block.rect.left - self.width
            else:
                self.rect.x = platform.rect.left - self.width

        # RIGHT COLLISION
        if (collided_block and dir_block == "right") or (collided_plat and dir_plat == "right"):
            if collided_block:
                self.rect.x = block.rect.right
            else:
                self.rect.x = platform.rect.right

        # TOP COLLISION
        if (collided_block and dir_block == "top") or (collided_plat and dir_plat == "top"):
            if self.jump_speed < 0:
                self.jump_speed = 0

            # IF COLLIDED WITH BLOCK
            if collided_block:
                self.rect.y = block.rect.y - self.height
                if self.on_block is None:
                    self.on_block = block
                    block.lifes -= 1

            # IF COLLIDED WITH PLATFORM
            if collided_plat:
                self.lock_platform = platform
                self.rect.y = platform.rect.top - self.height

            # ALLOW JUMPING FROM THE PLATFORM AND BLOCK
            if keys[K_UP]:
                self.jump_speed = self.jump_power

                # RESET LOCKED PLATFORM AND BLOCK
                self.lock_platform = None
                self.on_block = None

        # BOTTOM COLLISION
        if (collided_block and dir_block == "bottom") or (collided_plat and dir_plat == "bottom"):
            self.jump_speed = 0
            if collided_block:
                self.rect.y = block.rect.y + block.height
            else:
                self.rect.y = platform.rect.bottom


    # SHOOTING BULLETS
    def shooting(self, bullets, goomba, keys):
    
        # CHECK IF SHOOTING COOLDOWN IS ACTIVE
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

        # IF SPACE IS PRESSED AND COOLDOWN IS OVER, SHOOT A BULLET
        if keys[pg.K_SPACE] and self.shoot_cooldown == 0:

            # CREATE A BULLET
            bullet = Bullet(self.rect.x + self.width // 2, self.rect.y + self.height // 2 + 15, self.facing)

            # ADD BULLET TO THE BULLETS GROUP
            bullets.add(bullet)

            # RESET SHOOTING COOLDOWN
            self.shoot_cooldown = self.cooldown_time

        # CHECK FOR COLLISION BETWEEN BULLETS AND GOOMBA
        for bullet in bullets:

            # IF BULLET COLLIDES WITH GOOMBA, KILL BOTH
            if bullet.rect.colliderect(goomba.rect):
                bullet.kill()
                goomba.kill(self)


    # KILL THE PLAYER
    def kill(self):

        # FREEZE THE PLAYER PROPERTIES
        self.jump_speed = 0
        self.jump_power = 0
        self.horizontal_speed = 0
        self.alive = False


    # RESET THE PLAYER TO INITIAL STATE
    def reset(self):

        # RESET PLAYER POSITION
        self.rect = pg.Rect(100, SCREEN_HEIGHT - GRASS_HEIGHT - self.height, self.width, self.height)
        self.facing = "right"

        # RESET PLAYER PROPERTIES
        self.jump_speed = 0
        self.jump_power = JUMP_POWER
        self.horizontal_speed = PLAYER_SPEED

        # RESET LOCKED PLATFORM AND BLOCK
        self.lock_platform = None
        self.on_block = None

        # RESET PLAYER PROPERTIES
        self.alive = True
        self.score = 0

        # RESET SHOOTING COOLDOWN
        self.shoot_cooldown = 0


    # MOVE THE PLAYER
    def update(self, blocks, platforms, bullets, goomba):
        keys = pg.key.get_pressed()

        # MOVEMENT LEFT
        if keys[K_LEFT]:
            self.facing = "left"
            if self.rect.x > 0:
                self.rect.x -= self.horizontal_speed
            else: 
                self.rect.x = 0

        # MOVEMENT LEFT
        if keys[K_RIGHT]:
            self.facing = "right"
            if self.rect.x + self.width < SCREEN_WIDTH:
                self.rect.x += self.horizontal_speed
            else: 
                self.rect.x = SCREEN_WIDTH - self.width

        # IS PLAYER ON PLATFORM
        if self.lock_platform is not None:
            if (self.lock_platform.rect.left > self.rect.x + self.width) or (self.lock_platform.rect.right < self.rect.x):
                self.lock_platform = None

        # IS PLAYER ON BLOCK
        if self.on_block is not None:
            if (self.on_block.rect.left > self.rect.x + self.width) or (self.on_block.rect.right < self.rect.x):
                self.on_block = None

        # GRAVITY 
        if self.lock_platform is None:
            self.jump_speed -= self.gravity
            self.rect.y -= self.jump_speed
        else:
            self.jump_speed = 0
            self.rect.x += self.lock_platform.delta.x
            self.rect.y += self.lock_platform.delta.y
            if keys[K_UP]:
                self.jump_speed = self.jump_power
                self.lock_platform = None
        
        # COLLISION WITH BLOCKS AND PLATFORMS
        self.collisions(blocks, platforms, keys)

        # SHOOTING BULLETS
        self.shooting(bullets, goomba, keys)


    # DRAW THE PLAYER
    def draw(self, screen):

        # CHECK IF DEBUG SQUARE IS ENABLED
        if self.debug_square:
            color = RED

            # IF PLAYER IS ON LOCKED PLATFORM, SET COLOR TO GREEN
            if self.lock_platform is not None:
                color = GREEN

            # IF PLAYER IS ON BLOCK, SET COLOR TO BLUE
            elif self.on_block is not None:
                color = BLUE
            
            # DRAW THE DEBUG SQUARE
            pg.draw.rect(screen, color, pg.Rect(self.rect.x, self.rect.y, self.width, self.height))
        
        # DRAW THE PLAYER IMAGE BASED ON FACING DIRECTION
        if self.facing == "right":
            screen.blit(self.mario_right, (self.rect.x, self.rect.y))
        else:
            screen.blit(self.mario_left, (self.rect.x, self.rect.y))