import pygame
from settings import *
from keys import *
pygame.init()

running = True

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()
keys_rects = create_keys_rects(len(KEYS))
pressed_keys = set()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BLUE)
    draw_keys(screen, keys_rects, pressed_keys)
    pygame.display.flip()
    clock.tick(FPS)