import pygame
import sys

from GameLogic.Car import Car
from GameLogic.Track import Track
from assets import Color

pygame.init()

WIDTH, HEIGHT = 1280, 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neuroracer")

car1 = Car()
track1 = Track()

FPS = 60

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(FPS)

    # exit game loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(Color.OFF_WHITE)

    cam_x = car1.x - screen.get_width() / 2
    cam_y = car1.y - screen.get_height() / 2
    track1.draw(screen, cam_x, cam_y)

    car1.update()
    car1.draw(screen, cam_x, cam_y)


    pygame.display.flip() # writes the framebuffer on the screen

