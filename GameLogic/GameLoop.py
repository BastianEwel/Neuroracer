import pygame
import math
import sys

pygame.init()

screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

car_img = pygame.image.load("assets/car.png") # test


running: bool = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((30, 30, 30))

    screen.blit(car_img, (0, 0))

    pygame.display.flip()
    clock.tick(60)

