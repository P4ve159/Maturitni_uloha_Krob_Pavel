import pygame
from config import *
import math

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.rotozoom(pygame.image.load("Maturitni_uloha_Krob_Pavel\PavelKrob\obrazky\knight.png").convert_alpha(), 0, player_size)
        self.pos = pygame.math.Vector2(player_x, player_y)

        self.rect = self.image.get_rect(center=self.pos)
        self.attack_cooldown = 500
        self.now = 0
        self.speed = player_speed
        self.attacking = False
        self.attack_timer = 0
        self.attack_rect = None
        self.last_attack_time = 0
    def user_input(self):
        self.velocity_x = 0
        self.velocity_y = 0

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.velocity_y = -self.speed
        if keys[pygame.K_s]:
            self.velocity_y = self.speed
        if keys[pygame.K_d]:
            self.velocity_x = self.speed
        if keys[pygame.K_a]:
            self.velocity_x = -self.speed

        if self.velocity_x != 0 and self.velocity_y != 0: # moving diagonally
            self.velocity_x /= math.sqrt(2)
            self.velocity_y /= math.sqrt(2)
    def attack(self):
        self.now = pygame.time.get_ticks()
        if self.now - self.last_attack_time < self.attack_cooldown :
            return
        self.last_attack_time = self.now
        mouse_pos = pygame.mouse.get_pos()
        direction = mouse_pos - self.pos
        direction = direction.normalize()
        attack_pos = self.pos + direction * 100
        self.attack_pos = attack_pos
        self.attacking = True
        self.attack_timer = 10



    def move(self):
        self.pos += pygame.math.Vector2(self.velocity_x, self.velocity_y)
        self.rect.center = self.pos

    def update(self, selected_class, screen):
        if self.attacking:
            self.attack_timer -= 1

        if self.attack_timer <= 0:
            self.attacking = False
            self.attack_rect = None
        if self.attacking:
            if selected_class == "Knight":
                self.attack_rect = pygame.Rect(0, 0, 200, 200)
                self.attack_rect.center = self.attack_pos
                pygame.draw.rect(
                    screen,
                    (255, 0, 0),
                    self.attack_rect
                )
            else:
                self.attack_rect = pygame.Rect(0, 0, 150, 150)
                self.attack_rect.center = self.attack_pos
                pygame.draw.rect(
                    screen,
                    (255, 0, 0),
                    self.attack_rect
            )

        if selected_class == "Knight":
            self.image = pygame.transform.rotozoom(pygame.image.load("Maturitni_uloha_Krob_Pavel\PavelKrob\obrazky\knight.png").convert_alpha(), 0, player_size)
        else:
            self.image = pygame.transform.rotozoom(pygame.image.load("Maturitni_uloha_Krob_Pavel/PavelKrob/obrazky/assassin.png").convert_alpha(), 0, player_size)
        self.rect = self.image.get_rect(center=self.pos)
        self.user_input()
        self.move()