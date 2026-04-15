import pygame
import sys

from GameLogic.Car import Car
from GameLogic.Track import Track
from assets.Color import WHITE, LIGHT_GREY, NEAR_BLACK

pygame.init()

screen = pygame.display.set_mode((1600, 900))
pygame.display.set_caption("Neuroracer")
clock = pygame.time.Clock()

car1 = Car()
track1 = Track()

running = True

while running:
    screen.fill(NEAR_BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    track1.draw(screen)

    car1.update()
    car1.draw(screen)


    pygame.display.flip() # writes the framebuffer on the screen
    clock.tick(60)
