
import pygame
import random
from player import Player
from star import Star
from settings import Settings
import game_function as gf
from game_function import *


pygame.init()

settings = Settings()

screen = pygame.display.set_mode((settings.screen_width, settings.screen_height))

pygame.display.set_caption(settings.caption)

clock = pygame.time.Clock()

background = pygame.image.load(settings.image_background)

player = Player(screen)

stars = settings.stars

score = settings.score

font = pygame.font.SysFont(settings.font_type, settings.font_size)

running = settings.running
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    gf.event_check(player,settings)

    # Prevent player from leaving screen

    gf.boundaries_check(player,screen)


    # Create stars randomly
    gf.create_stars(stars,screen)

    # Move stars
    gf.move_stars(stars,settings)

    # Collision
    score = gf.collision(player,stars,score)

    # Remove stars outside screen
    gf.remove_stars(stars)

    # Draw everything
    gf.draw_in_screen(screen,background,player,stars,score,font)

    clock.tick(60)

pygame.quit()
