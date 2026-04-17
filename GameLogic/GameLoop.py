import pygame
import sys

from GameLogic.Car import Car
from GameLogic.Track import Track
from assets.Color import WHITE, LIGHT_GREY, NEAR_BLACK

pygame.init()

WIDTH, HEIGHT = 1600, 900

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neuroracer")

car1 = Car()
track1 = Track()

FPS = 60

def draw(win, images): #kann sein unnötig
    for img, pos in images:
        win.blit(img, pos)

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((0, 0, 0))
    track1.draw(screen)

    car1.update()
    car1.draw(screen)


    pygame.display.flip() # writes the framebuffer on the screen

