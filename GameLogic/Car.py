import math

import pygame

from assets.utils import blit_rotate_center, scale_image


class Car:
    RACE_CAR = scale_image(pygame.image.load("assets/car.png"), 1)

    def __init__(self):
        self.img = self.RACE_CAR
        self.x, self.y = 2646, 2661 # starting position
        self.vel = 0
        self.max_vel = 8
        self.acceleration = 0.2
        self.rotation_vel = 3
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

    def draw(self, screen, cam_x, cam_y):
        blit_rotate_center(screen, self.img, (self.x - cam_x, self.y - cam_y), self.angle)
