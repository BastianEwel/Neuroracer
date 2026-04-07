import pygame
import math
import sys

from assets.Color import WHITE, LIGHT_GRAY

pygame.init()

screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Neuroracer")
clock = pygame.time.Clock()

car_img = pygame.image.load("assets/car.png") # test car
x = 50
y = 50
width = 40
height = 60
vel = 3 # velocity



running = True

while running:
    screen.fill(LIGHT_GRAY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= vel
    if keys[pygame.K_RIGHT]:
        x += vel
    if keys[pygame.K_UP]:
        y -= vel
    if keys[pygame.K_DOWN]:
        y += vel

    screen.blit(car_img, (x, y))

    pygame.display.flip()
    clock.tick(60)

