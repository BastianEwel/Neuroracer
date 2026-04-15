import math

import pygame

from assets.Color import BLACK


class Car:
    def __init__(self):
        self.original_surface = pygame.Surface((30, 15))
        self.original_surface.fill(BLACK)
        self.x = 50
        self.y = 50
        self.velocity = 3
        self.angle = 0
        self.surface = self.original_surface
        self.rect = self.surface.get_rect(center=(self.x, self.y))

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.angle += 3
        if keys[pygame.K_RIGHT]:
            self.angle -= 3
        if keys[pygame.K_UP]:
            self.x += math.cos(math.radians(self.angle)) * self.velocity
            self.y -= math.sin(math.radians(self.angle)) * self.velocity
        if keys[pygame.K_DOWN]:
            self.x -= math.cos(math.radians(self.angle)) * self.velocity
            self.y += math.sin(math.radians(self.angle)) * self.velocity

        self.surface = pygame.transform.rotate(self.original_surface, self.angle)
        self.rect = self.surface.get_rect(center=(self.x, self.y))


    def draw(self, screen):
        screen.blit(self.surface, self.rect)
