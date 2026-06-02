
import pygame
import random

class Star:

    def __init__(self, screen):

        self.screen = screen

        self.image = pygame.image.load("./star_collector_game/images/star.bmp")

        self.rect = self.image.get_rect()

        self.rect.x = random.randint(0, 760)
        self.rect.y = -40

    def draw(self):

        self.screen.blit(self.image, self.rect)
