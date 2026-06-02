
import pygame

class Player:

    def __init__(self, screen):

        self.screen = screen

        self.image = pygame.image.load("player.bmp")

        self.rect = self.image.get_rect()

        self.rect.centerx = 400
        self.rect.bottom = 580

    def draw(self):
        self.screen.blit(self.image, self.rect)
