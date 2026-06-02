import random
from star import Star
import pygame
def event_check(player,settings):
    keys = pygame.key.get_pressed()

    if keys[pygame.K_RIGHT]:
        player.rect.x += settings.move_right

    if keys[pygame.K_LEFT]:
        player.rect.x -= settings.move_left

def boundaries_check(player,screen):
    # Prevent player from leaving screen
    screen_rect = screen.get_rect()
    if player.rect.left < 0:
        player.rect.left = 0

    if player.rect.right > screen_rect.right:
        player.rect.right = screen_rect.right

def draw_in_screen(screen,background,player,stars,score,font):
    # Draw everything
    screen.blit(background, (0, 0))

    player.draw()

    for star in stars:
        star.draw()

    score_image = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_image, (20, 20))

    pygame.display.flip()


def remove_stars(stars):
    for star in stars[:]:
        if star.rect.top > 600:
            stars.remove(star)



def collision(player,stars,score):
    for star in stars[:]:
        if player.rect.colliderect(star.rect):
            stars.remove(star)
            score += 1
    return score

def move_stars(stars,settings):
    for star in stars:
        star.rect.y += settings.move_star

def create_stars(stars,screen):
    if random.randint(1, 30) == 1:
        stars.append(Star(screen))
