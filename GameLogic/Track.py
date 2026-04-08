import pygame.draw
from assets.Color import LIGHT_GREY, BLACK, WHITE


class Track:

    def __init__(self):
        self.inner_points = [(20, 20), (20, 510), (510, 510), (510, 20)]
        self.outer_points = [(10, 10), (10, 500), (500, 500), (500, 10)]

    def draw(self, screen):
        pygame.draw.polygon(screen, LIGHT_GREY, self.inner_points)
        pygame.draw.polygon(screen, WHITE, self.outer_points)
