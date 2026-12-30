import numpy as np
import pygame
import sys

from GameLogic.Car import Car
from GameLogic.NeuronalNetwork import NeuronalNetwork
from GameLogic.Track import Track
from GameLogic.collision import segments_intersect
from assets import Color

pygame.init()

WIDTH, HEIGHT = 1280, 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neuroracer")

mode = "MANUAL"

### MODE = MANUAL ###

car1 = Car()
lap_started = False
lap_count = 0
was_on_line = False
track1 = Track()

### MODE = AI ###

population = [Car() for _ in range(10)]


FPS = 60
start_time = pygame.time.get_ticks()

running = True
clock = pygame.time.Clock()

font = pygame.font.SysFont("Courier New", 24)

def draw_hud(elapsed, lap_count):
    fps = int(clock.get_fps())
    text_surface = font.render(f"fps: {fps}", True, (0, 0, 0))
    screen.blit(text_surface, (10, 10))

    speed_surface = font.render(f"speed: {car1.vel}", True, (0, 0, 0))
    screen.blit(speed_surface, (10, 35))

    seconds = elapsed // 1000
    ms = elapsed % 1000
    time_surface = font.render(f"time: {seconds}.{ms:03d}", True, (0, 0, 0))
    screen.blit(time_surface, (10, 60))

    lap_surface = font.render(f"lap: {lap_count}", True, (0, 0, 0))
    screen.blit(lap_surface, (10, 85))

while running:
    clock.tick(FPS)

    # exit game loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:
                mode = "MANUAL"
            if event.key == pygame.K_a:
                mode = "AI"

    screen.fill(Color.OFF_WHITE)

    segments = track1.get_segments()

    if mode == "MANUAL":
        corners = car1.get_corners()

        car_sides = [
            (corners[0], corners[1]),
            (corners[1], corners[2]),
            (corners[2], corners[3]),
            (corners[3], corners[0])
        ]

        for a1, a2 in car_sides:
            for b1, b2 in segments:
                if segments_intersect(a1, a2, b1, b2):
                    car1.alive = False
                    car1.reset()
                    lap_started = False
                    was_on_line = False
                    elapsed = 0

        starting_line = track1.get_starting_line()

        on_line = False

        for a1, a2 in car_sides:
            for b1, b2 in starting_line:
                if segments_intersect(a1, a2, b1, b2):
                    on_line = True

        if on_line:
            if not was_on_line:
                if lap_started:
                    lap_count += 1
                lap_started = True
                start_time = pygame.time.get_ticks()
            was_on_line = True
        else:
            was_on_line = False

        if lap_started:
            elapsed = pygame.time.get_ticks() - start_time
        else:
            elapsed = 0

        draw_hud(elapsed, lap_count)

        cam_x = car1.x - screen.get_width() / 2
        cam_y = car1.y - screen.get_height() / 2
        track1.draw(screen, cam_x, cam_y)

        car1.update()
        car1.draw(screen, cam_x, cam_y, segments)

    elif mode == "AI":
        cam_x = population[0].x - screen.get_width() / 2
        cam_y = population[0].y - screen.get_height() / 2
        track1.draw(screen, cam_x, cam_y)

        for car in population:
            if car.alive:
                distances = car.get_ray_distances(segments)
                steering = float(car.net.forward(np.array(distances))[0])

                corners = car.get_corners()

                car_sides = [
                    (corners[0], corners[1]),
                    (corners[1], corners[2]),
                    (corners[2], corners[3]),
                    (corners[3], corners[0])
                ]

                for a1, a2 in car_sides:
                    for b1, b2 in segments:
                        if segments_intersect(a1, a2, b1, b2):
                            car.alive = False

                starting_line = track1.get_starting_line()

                car.update(steering)
                car.draw(screen, cam_x, cam_y, segments, draw_rays=False)

        if all(not car.alive for car in population):
            for pcar in population:
                pcar.reset()

    pygame.display.flip()  # writes the framebuffer on the screen