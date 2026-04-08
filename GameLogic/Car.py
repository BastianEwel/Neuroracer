import pygame

class Car:
    def __init__(self):
        self.car_img = pygame.image.load("assets/car.png")
        self.x = 50
        self.y = 50
        self.velocity = 3

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.x -= self.velocity
        if keys[pygame.K_RIGHT]:
            self.x += self.velocity
        if keys[pygame.K_UP]:
            self.y -= self.velocity
        if keys[pygame.K_DOWN]:
            self.y += self.velocity


    def draw(self, screen):
        screen.blit(self.car_img, (self.x, self.y))
