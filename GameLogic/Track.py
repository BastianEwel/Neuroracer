import pygame.draw
from assets.Color import LIGHT_GREY, BLACK, WHITE, DARK_GREEN


class Track:

    def __init__(self):
        self.outer_points = [
            (100, 100),
            (1500, 100),
            (1500, 800),
            (100, 800)
        ]
        self.inner_points = [
            (150, 150),
            (1450, 150),
            (1450, 750),
            (150, 750)
        ]

    def draw(self, screen):
        pygame.draw.polygon(screen, LIGHT_GREY, self.outer_points)
        pygame.draw.polygon(screen, DARK_GREEN, self.inner_points)
