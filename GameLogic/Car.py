import math

import pygame
from assets import Color

from assets.utils import blit_rotate_center, scale_image


class Car:
    RACE_CAR = scale_image(pygame.image.load("assets/car.png"), 1)
    car_length = 40
    car_height = 20

    def __init__(self):
        self.original_car = pygame.Surface((self.car_length, self.car_height), pygame.SRCALPHA)
        self.original_car.fill(Color.RACE_COLOR)
        self.x, self.y = 2160, 539 # starting position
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

    def reset(self):
        self.x, self.y = 2160, 539
        self.vel = 0
        self.angle = 0

    def get_corners(self) -> list:
        center = (self.x + self.car_length / 2, self.y + self.car_height / 2)
        half_length = self.car_length / 2
        half_height = self.car_height / 2

        offsets = [
            (-half_length, -half_height),
            (+half_length, -half_height),
            (+half_length, +half_height),
            (-half_length, +half_height)
        ]

        corners = []

        for dx, dy in offsets:
            rotated_x = dx * math.cos(self.angle) - dy * math.sin(self.angle)
            rotated_y = dx * math.sin(self.angle) + dy * math.cos(self.angle)
            corners.append((self.x + rotated_x, self.y + rotated_y))

        return corners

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
        blit_rotate_center(screen, self.original_car, (self.x - cam_x, self.y - cam_y), self.angle)
