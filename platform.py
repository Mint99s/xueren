import pygame
import os
from config import *

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, is_ground=False):
        super().__init__()
        
        assets_path = os.path.join(os.path.dirname(__file__), 'assets', 'images')
        
        self.is_ground = is_ground
        
        if is_ground:
            source_image = pygame.image.load(os.path.join(assets_path, 'ground.png')).convert_alpha()
            if width != SCREEN_WIDTH or height != 50:
                self.image = pygame.Surface((width, height), pygame.SRCALPHA)
                scaled = pygame.transform.scale(source_image, (width, height))
                self.image.blit(scaled, (0, 0))
            else:
                self.image = source_image
        else:
            source_image = pygame.image.load(os.path.join(assets_path, 'platform.png')).convert_alpha()
            if width != 200 or height != 20:
                self.image = pygame.Surface((width, height), pygame.SRCALPHA)
                scaled = pygame.transform.scale(source_image, (width, height))
                self.image.blit(scaled, (0, 0))
            else:
                self.image = source_image
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = width
        self.height = height

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def collide_bottom(self, rect):
        if rect.colliderect(self.rect):
            if rect.bottom > self.rect.top and rect.top < self.rect.top:
                return True
        return False

    def get_top_y(self):
        return self.rect.top
