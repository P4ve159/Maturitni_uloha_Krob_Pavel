import pygame
from config import *
import math
import random

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        self.hp = 100
        self.alive = True
        self.hit = False
        side = random.randint(1, 4)
        if side == 1:  # nahoře
            x = random.randint(0, WIDTH)
            y = random.randint(0, 80)

        elif side == 2:  # dole
            x = random.randint(0, WIDTH)
            y = random.randint(HEIGHT - 80, HEIGHT)

        elif side == 3:  # vlevo
            x = random.randint(0, 80)
            y = random.randint(0, HEIGHT)

        else:  # vpravo
            x = random.randint(WIDTH - 80, WIDTH)
            y = random.randint(0, HEIGHT)
        self.pos = pygame.Vector2(x, y)
        self.speed=player_speed/2
        self.rect = pygame.Rect(0, 0, 40, 40)
        self.rect.center = self.pos
        self.alive = True
    def update(self, player):
        direction = player.pos - self.pos
        if direction.length() > 0:
            direction = direction.normalize()
        self.pos += direction * self.speed
        self.rect.center = self.pos
        
    def draw(self, screen):
        pygame.draw.rect(screen, (0, 0, 0), self.rect)


    def take_damage(self, damage):
        self.hp -= damage

        if self.hp <= 0:
            self.alive = False