import pygame
class Settings:
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.stars = []
        self.score = 0
        self.caption ="Star Collector"
        self.running = True
        self.font_type = None
        self.font_size = 40
        self.image_background= "./star_collector_game/images/background.bmp"
        self.move_star  = 4
        self.move_right = 5
        self.move_left = 5
