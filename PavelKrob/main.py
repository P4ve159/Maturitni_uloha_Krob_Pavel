# Import knihoven

import pygame
import sys


from config import *

from db import save_score
from auth import draw_auth, handle_auth_event
from menu import draw_menu
from settings import draw_settings
from character_select import draw_character_select
from player import Player
from enemies import Enemy
from deathscreen import draw_death_screen

# Inicializace pygame

mode = "login"
active = "user"
username = ""
password = ""
msg = ""
current_user_id = None
last_boxes = None

pygame.init()
high_score = 0

SPAWN_ENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_ENEMY, 5000)

enemies = []
enemies.append(Enemy())

screen = pygame.display.set_mode((WIDTH, HEIGHT))
# Nastaveni herniho okna
BACKGROUND = pygame.image.load("Maturitni_uloha_Krob_Pavel\PavelKrob\obrazky\OIP.png").convert()

BACKGROUND = pygame.transform.scale(BACKGROUND, (WIDTH, HEIGHT))

lvl = pygame.image.load("Maturitni_uloha_Krob_Pavel\PavelKrob\obrazky\dungeon.png").convert()
lvl = pygame.transform.scale(lvl, (WIDTH, HEIGHT))

pygame.display.set_caption("Endless Cinderia")

# Font pro texty
player = Player()
font = pygame.font.SysFont(None, 50)

# Aktualne zobrazena obrazovka

game_state = "auth"

# Ulozeni vybrane postavy


selected_class = None

score = 0

# Hlavni herni smycka

running = True

clock = pygame.time.Clock()
while running:
    clock.tick(60)
    # Vyplneni pozadi


    if score > high_score:
        high_score = score

    keyState = pygame.key.get_pressed()

    if game_state != "play" :
        screen.blit(BACKGROUND, (0,0))
    else:
        screen.blit(lvl, (0,0))



    # Zpracovani vstupu od uzivatele

    for event in pygame.event.get():

        if event.type == SPAWN_ENEMY:
            if game_state == "play":
                enemies.append(Enemy())
        # Zavreni okna

        if event.type == pygame.QUIT:
            running = False

        elif game_state == "auth" and last_boxes is not None:
                mode, active, username, password, msg, uid = handle_auth_event(
                    event, mode, active, username, password, last_boxes
                )
                if uid is not None:
                    current_user_id = uid
                    game_state = "menu"
        # Kliknuti mysi
        
        if event.type == pygame.MOUSEBUTTONDOWN :
            # Obsluha hlavniho menu
            if game_state == "play":
                player.attack()

            if game_state == "menu":

                if play_button.collidepoint(event.pos):
                    game_state = "character_select"
                    score = 0

                elif settings_button.collidepoint(event.pos):
                    game_state = "settings"

                elif exit_button.collidepoint(event.pos):
                    running = False
            

            # Obsluha settings

            elif game_state == "settings":

                if back_button.collidepoint(event.pos):
                    game_state = "menu"

            elif game_state == "death":

                if back_button.collidepoint(event.pos):
                    game_state = "menu"

            # Obsluha vyberu postavy

            elif game_state == "character_select":

                if knight_button.collidepoint(event.pos):

                    selected_class = "Knight"
                    game_state = "play"
                    print(f"Player picked {selected_class}")

                elif assassin_button.collidepoint(event.pos):

                    selected_class = "Assassin"
                    game_state = "play"
                    print(f"Player picked {selected_class}")

                elif back_button.collidepoint(event.pos):

                    game_state = "menu"
    


    # Vykresleni hlavniho menu

    if game_state == "menu":
        enemies = []

        draw_menu(
            screen,
            font,
            play_button,
            settings_button,
            exit_button
        )

    # Vykresleni settings

    elif game_state == "settings":

        draw_settings(
            screen,
            font,
            back_button
        )

    # Vykresleni vyberu postavy

    elif game_state == "character_select":

        draw_character_select(
            screen,
            font,
            knight_button,
            assassin_button,
            back_button
        )

    elif game_state == "death":
        
        draw_death_screen(
            screen,
            font,
            back_button,
            score,
            high_score
        )

    elif game_state == "auth":
        last_boxes = draw_auth(
            screen,
            WIDTH,
            mode,
            active,
            username,
            password,
            msg,
        )

    elif game_state == "play":
        if keyState[pygame.K_ESCAPE]:
            print("escape")
            game_state = "menu"
        screen.blit(player.image, player.rect)
        player.update(selected_class,screen)
        for enemy in enemies:
            enemy.update(player)
            enemy.draw(screen)
            if player.attacking and player.attack_rect is not None:
                if enemy.rect.colliderect(player.attack_rect) and not enemy.hit:
                    enemy.take_damage(DAMAGE)
                    enemy.hit = True

                    if not enemy.alive:
                        score += 100
            if enemy.rect.colliderect(player.rect):
                if score > 0 and current_user_id is not None:
                    save_score(current_user_id, score, selected_class)
                game_state = "death"
                print(score)
        if not player.attacking:
            for enemy in enemies:
                enemy.hit = False
        enemies = [enemy for enemy in enemies if enemy.alive]
    # Obnoveni obrazovky

    pygame.display.flip()

# Ukonceni hry

pygame.quit()
sys.exit()