
import pygame

class Player:

    def __init__(self, screen):

        self.screen = screen

        self.image = pygame.image.load("./star_collector_game/images/player.bmp")

        self.image = pygame.transform.scale(self.image,(50,50))

        self.rect = self.image.get_rect()

        self.screen_rect = self.screen.get_rect()

        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

    def draw(self):
        self.screen.blit(self.image, self.rect)
