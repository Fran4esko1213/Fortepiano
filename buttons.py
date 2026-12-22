from pygame import *
from settings import *

class Buton:
    def __init__(self,x,y,width,height,text,action = None):
        self.rect = Rect(x,y, width,height)
        self.text = text
        self.action = action
        self.color_idle = GREEN
        self.color_hover = LIGHT_GREAN
        self.color_border = BLACK
        self.text_color = BLACK

    def draw(self, screen, font):
        mouse_pos = mouse.get_pos()

        color = self.color_hover if self.rect.collidepoint(mouse_pos) else self.color_idle
        draw.rect(screen,color,self.rect)
        draw.rect(screen,self.color_border, self.rect,2)
        text_surf = font.render(self.text, True,self.text_color)
        text_rect = text_surf.get_rect(center= self.rect.center)
        screen.blit(text_surf,text_rect)

    def handle_event(self, event):
        if event.type == MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos) and self.action:
                self.action()

