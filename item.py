import pygame
import os
import random
from config import *
from enum import Enum

class ItemType(Enum):
    HEALTH = 1
    SPEED = 2
    POWER = 3
    SCORE = 4

class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type=None):
        super().__init__()
        
        assets_path = os.path.join(os.path.dirname(__file__), 'assets', 'images')
        
        if item_type is None:
            item_type = random.choice(list(ItemType))
        
        self.item_type = item_type
        
        if item_type == ItemType.HEALTH:
            self.image = pygame.image.load(os.path.join(assets_path, 'item_health.png')).convert_alpha()
            self.name = "生命值"
            self.effect = "heal"
            self.value = 1
        elif item_type == ItemType.SPEED:
            self.image = pygame.image.load(os.path.join(assets_path, 'item_speed.png')).convert_alpha()
            self.name = "速度提升"
            self.effect = "speed"
            self.value = 300
        elif item_type == ItemType.POWER:
            self.image = pygame.image.load(os.path.join(assets_path, 'item_power.png')).convert_alpha()
            self.name = "力量提升"
            self.effect = "power"
            self.value = 300
        elif item_type == ItemType.SCORE:
            self.image = pygame.image.load(os.path.join(assets_path, 'item_score.png')).convert_alpha()
            self.name = "分数"
            self.effect = "score"
            self.value = 200
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.vel_y = 0
        self.on_ground = False
        
        self.float_offset = 0
        self.float_speed = 0.05
        self.float_timer = 0
        
        self.alive = True
        self.lifetime = 600
        self.life_timer = 0

    def update(self, platforms):
        self.vel_y += GRAVITY * 0.5
        self.vel_y = min(self.vel_y, 5)
        
        self.rect.y += self.vel_y
        
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.vel_y = 0
                    self.on_ground = True
        
        self.float_timer += self.float_speed
        self.float_offset = int(2 * pygame.math.sin(self.float_timer))
        
        self.life_timer += 1
        if self.life_timer >= self.lifetime:
            self.alive = False

    def apply_effect(self, player):
        if self.effect == "heal":
            player.heal(self.value)
            return f"+{self.value} 生命值"
        elif self.effect == "speed":
            player.get_speed_boost(self.value)
            return "速度提升!"
        elif self.effect == "power":
            player.get_power_boost(self.value)
            return "力量提升!"
        elif self.effect == "score":
            player.add_score(self.value)
            return f"+{self.value} 分!"
        return ""

    def draw(self, screen):
        draw_y = self.rect.y + self.float_offset
        
        if self.life_timer > self.lifetime - 120:
            if self.life_timer % 20 < 10:
                screen.blit(self.image, (self.rect.x, draw_y))
        else:
            screen.blit(self.image, (self.rect.x, draw_y))

    @staticmethod
    def get_random_type():
        weights = [0.2, 0.25, 0.25, 0.3]
        return random.choices(list(ItemType), weights=weights, k=1)[0]
