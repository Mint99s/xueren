import pygame
import os
from config import *
from enum import Enum

class SnowballState(Enum):
    FLYING = 1
    ROLLING = 2
    STATIONARY = 3
    WRAPPED = 4

class SnowballSize(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3

class Snowball(pygame.sprite.Sprite):
    def __init__(self, x, y, direction_right, is_bigger=False):
        super().__init__()
        
        assets_path = os.path.join(os.path.dirname(__file__), 'assets', 'images')
        
        self.images = {
            SnowballSize.SMALL: pygame.image.load(os.path.join(assets_path, 'snowball_small.png')).convert_alpha(),
            SnowballSize.MEDIUM: pygame.image.load(os.path.join(assets_path, 'snowball_medium.png')).convert_alpha(),
            SnowballSize.LARGE: pygame.image.load(os.path.join(assets_path, 'snowball_large.png')).convert_alpha()
        }
        
        self.size = SnowballSize.MEDIUM if is_bigger else SnowballSize.SMALL
        self.image = self.images[self.size]
        self.rect = self.image.get_rect()
        
        self.rect.x = x - self.rect.width // 2
        self.rect.y = y - self.rect.height // 2
        
        self.state = SnowballState.FLYING
        self.direction_right = direction_right
        
        self.vel_x = SNOWBALL_SPEED if direction_right else -SNOWBALL_SPEED
        self.vel_y = 0
        
        self.hits = 0
        self.max_hits = 5
        
        self.wrapped_enemy = None
        self.wrap_timer = 0
        self.wrap_duration = 300
        
        self.rolling_speed = 6
        
        self.damage = 1
        self.alive = True

    def update(self, platforms):
        if self.state == SnowballState.FLYING:
            self.rect.x += self.vel_x
            
            if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH:
                self.alive = False
        
        elif self.state == SnowballState.ROLLING:
            self.vel_y += GRAVITY
            self.vel_y = min(self.vel_y, 10)
            
            old_x = self.rect.x
            old_y = self.rect.y
            
            self.rect.x += self.vel_x
            self.rect.y += self.vel_y
            
            bounced = False
            if self.rect.left < 0:
                self.rect.left = 0
                self.vel_x = -self.vel_x
                self.direction_right = not self.direction_right
                bounced = True
            if self.rect.right > SCREEN_WIDTH:
                self.rect.right = SCREEN_WIDTH
                self.vel_x = -self.vel_x
                self.direction_right = not self.direction_right
                bounced = True
            
            for platform in platforms:
                if self.rect.colliderect(platform.rect):
                    if self.vel_y > 0:
                        self.rect.bottom = platform.rect.top
                        self.vel_y = 0
            
            if self.wrapped_enemy:
                if self.wrapped_enemy.alive:
                    self.wrapped_enemy.rect.center = self.rect.center
                    self.wrapped_enemy.vel_x = self.vel_x
                    self.wrapped_enemy.vel_y = self.vel_y
                else:
                    self.wrapped_enemy = None
                    self.alive = False
        
        elif self.state == SnowballState.WRAPPED:
            if self.wrapped_enemy:
                if self.wrapped_enemy.alive:
                    self.wrap_timer += 1
                    if self.wrap_timer >= self.wrap_duration:
                        self.unwrap()
                else:
                    self.wrapped_enemy = None
                    self.alive = False
            else:
                self.alive = False
        
        elif self.state == SnowballState.STATIONARY:
            self.vel_y += GRAVITY
            self.vel_y = min(self.vel_y, 10)
            self.rect.y += self.vel_y
            
            for platform in platforms:
                if self.rect.colliderect(platform.rect):
                    if self.vel_y > 0:
                        self.rect.bottom = platform.rect.top
                        self.vel_y = 0

    def grow(self):
        if self.size == SnowballSize.SMALL:
            self.size = SnowballSize.MEDIUM
        elif self.size == SnowballSize.MEDIUM:
            self.size = SnowballSize.LARGE
        
        old_center = self.rect.center
        self.image = self.images[self.size]
        self.rect = self.image.get_rect()
        self.rect.center = old_center
        
        self.damage += 1
        self.hits += 1
        self.rolling_speed = 8 if self.size == SnowballSize.LARGE else 6

    def hit_enemy(self, enemy):
        if self.state == SnowballState.FLYING:
            self.grow()
            
            if self.size == SnowballSize.LARGE:
                self.state = SnowballState.WRAPPED
                self.wrapped_enemy = enemy
                self.wrap_timer = 0
                enemy.freeze(self)
                return True
            else:
                self.state = SnowballState.STATIONARY
                self.vel_x = 0
                return True
        
        elif self.state == SnowballState.ROLLING:
            return True
        
        return False

    def start_rolling(self, direction_right):
        if self.state in [SnowballState.WRAPPED, SnowballState.STATIONARY]:
            self.state = SnowballState.ROLLING
            self.direction_right = direction_right
            self.vel_x = self.rolling_speed if direction_right else -self.rolling_speed

    def unwrap(self):
        if self.wrapped_enemy:
            self.wrapped_enemy.unfreeze()
            self.wrapped_enemy = None
        self.alive = False

    def get_collision_damage(self):
        return self.damage + self.hits

    def draw(self, screen):
        screen.blit(self.image, self.rect)
