
import pygame
import random
from player import Player
from star import Star

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Star Collector")

clock = pygame.time.Clock()

background = pygame.image.load("images/background.bmp")

player = Player(screen)

stars = []

score = 0

font = pygame.font.SysFont(None, 40)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT]:
        player.rect.x += 5

    if keys[pygame.K_LEFT]:
        player.rect.x -= 5

    # Prevent player from leaving screen
    if player.rect.left < 0:
        player.rect.left = 0

    if player.rect.right > 800:
        player.rect.right = 800

    # Create stars randomly
    if random.randint(1, 30) == 1:
        stars.append(Star(screen))

    # Move stars
    for star in stars:
        star.rect.y += 4

    # Collision
    for star in stars[:]:
        if player.rect.colliderect(star.rect):
            stars.remove(star)
            score += 1

    # Remove stars outside screen
    for star in stars[:]:
        if star.rect.top > 600:
            stars.remove(star)

    # Draw everything
    screen.blit(background, (0, 0))

    player.draw()

    for star in stars:
        star.draw()

    score_image = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_image, (20, 20))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
