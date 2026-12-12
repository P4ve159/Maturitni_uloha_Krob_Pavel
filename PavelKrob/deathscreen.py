import pygame
from config import *

def draw_death_screen(screen, font, exit_button, score, high_score):

    title = font.render(f"Score: {score}",True, WHITE)
    high = font.render(f"new high score: {score}",True, WHITE)

    screen.blit(title, (730, 150))

    pygame.draw.rect(screen, RED, exit_button)

    screen.blit(exit_text, exit_text.get_rect(center=exit_button.center))