import pygame
from db import login_user, register_user

FONT = None


def draw_auth(screen, width, mode, active, username, password, msg):
    global FONT
    if FONT is None:
        FONT = pygame.font.SysFont(None, 30)

    screen.fill((25, 25, 35))

    u_box = pygame.Rect(width // 2 - 140, 180, 280, 38)
    p_box = pygame.Rect(width // 2 - 140, 250, 280, 38)
    btn_ok = pygame.Rect(width // 2 - 140, 315, 132, 40)
    btn_switch = pygame.Rect(width // 2 + 8, 315, 132, 40)

    pygame.draw.rect(screen, (60, 60, 80), u_box, 2 if active == "user" else 1)
    pygame.draw.rect(screen, (60, 60, 80), p_box, 2 if active == "pass" else 1)
    pygame.draw.rect(screen, (50, 120, 220), btn_ok)
    pygame.draw.rect(screen, (80, 80, 100), btn_switch)

    screen.blit(FONT.render("Login" if mode == "login" else "Registrace", True, (255, 255, 255)), (width // 2 - 60, 120))
    screen.blit(FONT.render(username, True, (255, 255, 255)), (u_box.x + 8, u_box.y + 8))
    screen.blit(FONT.render("*" * len(password), True, (255, 255, 255)), (p_box.x + 8, p_box.y + 8))
    screen.blit(FONT.render("OK", True, (255, 255, 255)), (btn_ok.x + 50, btn_ok.y + 10))
    screen.blit(FONT.render("Prepnout", True, (255, 255, 255)), (btn_switch.x + 22, btn_switch.y + 10))

    if msg:
        screen.blit(FONT.render(msg, True, (255, 100, 100)), (width // 2 - 140, 375))

    return u_box, p_box, btn_ok, btn_switch


def handle_auth_event(event, mode, active, username, password, boxes):
    u_box, p_box, btn_ok, btn_switch = boxes
    msg = ""

    if event.type == pygame.MOUSEBUTTONDOWN:
        if u_box.collidepoint(event.pos):
            active = "user"
        elif p_box.collidepoint(event.pos):
            active = "pass"
        elif btn_switch.collidepoint(event.pos):
            mode = "register" if mode == "login" else "login"
        elif btn_ok.collidepoint(event.pos):
            ok, res = login_user(username, password) if mode == "login" else register_user(username, password)
            if ok:
                return mode, active, username, password, "", res
            msg = str(res)

    elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_TAB:
            active = "pass" if active == "user" else "user"
        elif event.key == pygame.K_BACKSPACE:
            if active == "user":
                username = username[:-1]
            else:
                password = password[:-1]
        elif event.key == pygame.K_RETURN:
            ok, res = login_user(username, password) if mode == "login" else register_user(username, password)
            if ok:
                return mode, active, username, password, "", res
            msg = str(res)
        elif event.unicode and event.unicode.isprintable():
            if active == "user" and len(username) < 25:
                username += event.unicode
            elif active == "pass" and len(password) < 40:
                password += event.unicode

    return mode, active, username, password, msg, None