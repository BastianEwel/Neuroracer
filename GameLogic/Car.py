import math

import pygame

from GameLogic.NeuronalNetwork import NeuronalNetwork
from GameLogic.raycasts import cast_ray, ray_smallest_dist
from assets import Color

from assets.utils import blit_rotate_center, scale_image


class Car:
    car_mid = (20, 10)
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
        self.net = NeuronalNetwork()
        self.alive = True

    def rotate(self, left=False, right=False):
        if left:
            self.angle += self.rotation_vel
        elif right:
            self.angle -= self.rotation_vel

    def reset(self):
        self.x, self.y = 2160, 539
        self.vel = 0
        self.angle = 0
        self.alive = True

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

    def update(self, steering=None):
        if self.alive :
            if steering is None:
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
            else:
                self.angle += steering * self.rotation_vel

                self.x += math.cos(math.radians(self.angle)) * self.max_vel
                self.y -= math.sin(math.radians(self.angle)) * self.max_vel

    def draw(self, screen, cam_x, cam_y, segments, draw_rays=True):
        if self.alive :
            angles = [-90, -75, -60, -45, -30, -15, 0, 15, 30, 45, 60, 75, 90]
            if draw_rays:
                for angle in angles:
                    result_ray = ray_smallest_dist((self.x + self.car_mid[0], self.y + self.car_mid[1]), segments, self.angle, angle)
                    if result_ray[1] is not None:
                        pygame.draw.line(screen, Color.LIGHT_GREY,
                                     (self.x + self.car_mid[0] - cam_x, self.y + self.car_mid[1] - cam_y),
                                     (result_ray[1][0] - cam_x, result_ray[1][1] - cam_y))

            blit_rotate_center(screen, self.original_car, (self.x - cam_x, self.y - cam_y), self.angle)

    def get_ray_distances(self, segments):
        distances = []
        angles = [-90, -75, -60, -45, -30, -15, 0, 15, 30, 45, 60, 75, 90]

        for angle in angles:
            result_ray = ray_smallest_dist((self.x + self.car_mid[0], self.y + self.car_mid[1]), segments, self.angle, angle)
            if result_ray[0] == float('inf'):
                distances.append(1.0)
            else:
                distances.append(result_ray[0] / 3000) # ray_length = 3000

        return distances