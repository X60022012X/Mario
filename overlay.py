import pygame as pg
from constants import *
from images import coin

# OVERLAY FUNCTION TO DISPLAY SCORE, FPS, AND GAME OVER SCREEN
def overlay(screen, fps, player):

  # DRAW SCORE
  score_font = pg.font.SysFont("Arial", 60)
  score_text = score_font.render(f"SCORE:  {player.score}", True, (0, 0, 0))
  screen.blit(score_text, (12,9))
  screen.blit(coin, (score_text.get_width() + 30, 18))

  # DRAW FPS
  fps_font = pg.font.SysFont("Arial", 20)
  fps_text = fps_font.render(f"FPS: {int(fps)}", True, (0, 0, 0))
  screen.blit(fps_text, (12, 75))

  # DRAW GAME OVER SCREEN IF PLAYER IS NOT ALIVE
  if not player.alive:
      
      # CREATE A SEMI-TRANSPARENT OVERLAY
      overlay = pg.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pg.SRCALPHA)
      overlay.fill((0, 0, 0, 128)) 
      screen.blit(overlay, (0, 0))

      # DRAW GAME OVER TEXT
      game_over_font = pg.font.SysFont("Arial", 90)
      game_over_text = game_over_font.render("GAME OVER", True, (255, 0, 0))
      screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 2 - game_over_text.get_height() // 2))