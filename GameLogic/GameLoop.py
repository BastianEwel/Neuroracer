import pygame
import sys

from GameLogic.Car import Car
from GameLogic.Track import Track
from GameLogic.collision import segments_intersect
from assets import Color

pygame.init()

WIDTH, HEIGHT = 1280, 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neuroracer")

car1 = Car()
track1 = Track()

FPS = 60
start_time = pygame.time.get_ticks()

running = True
clock = pygame.time.Clock()

font = pygame.font.SysFont("Courier New", 24)

while running:
    clock.tick(FPS)

    # exit game loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(Color.OFF_WHITE)

    fps = int(clock.get_fps())
    text_surface = font.render(f"fps: {fps}", True, (0, 0, 0))
    screen.blit(text_surface, (10, 10))
    elapsed = pygame.time.get_ticks() - start_time
    seconds = elapsed // 1000
    ms = elapsed % 1000
    time_surface = font.render(f"time: {seconds}.{ms:03d}", True, (0, 0, 0))
    screen.blit(time_surface, (10, 35))

    corners = car1.get_corners()
    segments = track1.get_segments()

    car_sides = [
    (corners[0], corners[1]),
    (corners[1], corners[2]),
    (corners[2], corners[3]),
    (corners[3], corners[0])
    ]

    for a1, a2 in car_sides:
        for b1, b2 in segments:
            if segments_intersect(a1, a2, b1, b2):
                car1.reset()
                start_time = pygame.time.get_ticks()

    cam_x = car1.x - screen.get_width() / 2
    cam_y = car1.y - screen.get_height() / 2
    track1.draw(screen, cam_x, cam_y)

    car1.update()
    car1.draw(screen, cam_x, cam_y)


    pygame.display.flip() # writes the framebuffer on the screen

