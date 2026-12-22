import pygame
from settings import *
from keys import *
from sounds import *
from buttons import *

pygame.init()

running = True

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()
keys_rects = create_keys_rects(len(KEYS))
pressed_keys = set()

sounds = load_sounds(KEYS)
keys_list = list(KEYS.keys())
button_font = font.SysFont("Arial",24)

def start_game(): pass
def open_settings():pass
def exit_game(): quit()

buttons = [Buton(60,20,120,40, "settings", open_settings)]

while running:
    for event in pygame.event.get():
        for button in buttons:
            button.handle_event(event)
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            for i, rect in enumerate(keys_rects):
                if rect.collidepoint(pos):
                    sounds[keys_list[i]].play()
                    pressed_keys.add(i)
        if event.type == pygame.MOUSEBUTTONUP:
            pos = event.pos
            for i, rect in enumerate(keys_rects):
                if rect.collidepoint(pos) and i in pressed_keys:
                    pressed_keys.remove(i)
        if event.type == KEYDOWN:
            k = key.name(event.key)
            if k in sounds:
                sounds[k].play()
                index = keys_list.index(k)
                pressed_keys.add(index)
        if event.type == KEYUP:
            k = key.name(event.key)
            if k in sounds:
                index = keys_list.index(k)
                if index in pressed_keys:
                    pressed_keys.remove(index)

    screen.fill(BLUE)
    for buton in buttons:
        buton.draw(screen, button_font)

    draw_keys(screen, keys_rects, pressed_keys)
    pygame.display.flip()
    clock.tick(FPS)