from pygame import *
from settings import *
def draw_key_effect(screen, rect, is_pressed = False):
    base_color = GREEN if not is_pressed else LIGHT_GREAN
    border_color = BLACK

    draw.rect(screen,base_color,rect,border_radius=8)
    draw.rect(screen,border_color,rect,2,border_radius=8)