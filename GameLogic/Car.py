import math

import pygame

from assets.Color import BLACK
from assets.utils import blit_rotate_center


class Car:
    RACE_CAR = pygame.image.load("assets/car.png")

    def __init__(self):
        self.img = self.RACE_CAR
        self.x = 50
        self.y = 50
        self.vel = 0
        self.max_vel = 3
        self.acceleration = 0.1
        self.rotation_vel = 2
        self.angle = 0

    def rotate(self, left=False, right=False):
        if left:
            self.angle += self.rotation_vel
        elif right:
            self.angle -= self.rotation_vel

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.angle += self.rotation_vel
        if keys[pygame.K_RIGHT]:
            self.angle -= self.rotation_vel
        if keys[pygame.K_UP]:
            self.vel = min(self.vel + self.acceleration, self.max_vel)
        elif keys[pygame.K_DOWN]:
            self.vel = max(self.vel - self.acceleration, -self.max_vel / 2)
        else:
            if self.vel > 0:
                self.vel = max(self.vel - self.acceleration, 0)
            elif self.vel < 0:
                self.vel = min(self.vel + self.acceleration, 0)

        self.x += math.cos(math.radians(self.angle)) * self.vel
        self.y -= math.sin(math.radians(self.angle)) * self.vel

    def draw(self, screen):
        blit_rotate_center(screen, self.img, (self.x, self.y), self.angle)
