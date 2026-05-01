import pygame
import os
import random
from config import *
from enum import Enum

class EnemyState(Enum):
    NORMAL = 1
    FROZEN = 2
    ROLLING = 3

class EnemyType(Enum):
    NORMAL = 1
    BOSS = 2

class Enemy(pygame.sprite.Sprite):
    def __init__(self, game, x, y, enemy_type=EnemyType.NORMAL):
        super().__init__()
        self.game = game
        
        assets_path = os.path.join(os.path.dirname(__file__), 'assets', 'images')
        
        self.enemy_type = enemy_type
        
        if enemy_type == EnemyType.BOSS:
            self.image = pygame.image.load(os.path.join(assets_path, 'enemy_boss.png')).convert_alpha()
            self.health = 10
            self.speed = ENEMY_SPEED * 0.8
            self.points = 500
        else:
            self.image = pygame.image.load(os.path.join(assets_path, 'enemy_normal.png')).convert_alpha()
            self.health = 3
            self.speed = ENEMY_SPEED
            self.points = 100
        
        self.original_image = self.image.copy()
        self.rect = self.image.get_rect()
        
        self.rect.x = x
        self.rect.y = y
        
        self.vel_x = self.speed if random.choice([True, False]) else -self.speed
        self.vel_y = 0
        
        self.state = EnemyState.NORMAL
        self.frozen_snowball = None
        
        self.facing_right = self.vel_x > 0
        
        self.on_ground = False
        
        self.max_health = self.health
        self.alive = True
        
        self.ai_timer = 0
        self.ai_change_interval = 120
        
        self.hit_cooldown = {}
        self.cooldown_time = 30

    def update(self, platforms, player=None):
        if self.state == EnemyState.FROZEN:
            return
        
        if self.state == EnemyState.ROLLING:
            if self.frozen_snowball and self.frozen_snowball.alive:
                return
            else:
                self.vel_y += GRAVITY
                self.vel_y = min(self.vel_y, 10)
                
                self.rect.x += self.vel_x
                self.rect.y += self.vel_y
                
                if self.rect.left < 0:
                    self.rect.left = 0
                    self.vel_x = -self.vel_x
                if self.rect.right > SCREEN_WIDTH:
                    self.rect.right = SCREEN_WIDTH
                    self.vel_x = -self.vel_x
                
                for platform in platforms:
                    if self.rect.colliderect(platform.rect):
                        if self.vel_y > 0:
                            self.rect.bottom = platform.rect.top
                            self.vel_y = 0
                            self.on_ground = True
                return
        
        self.vel_y += GRAVITY
        self.vel_y = min(self.vel_y, 10)
        
        self.ai_timer += 1
        if self.ai_timer >= self.ai_change_interval:
            self.ai_timer = 0
            if random.random() < 0.5:
                self.vel_x = -self.vel_x
                self.facing_right = self.vel_x > 0
        
        if player:
            if self.enemy_type == EnemyType.BOSS:
                if player.rect.centerx < self.rect.centerx and self.vel_x > 0:
                    if random.random() < 0.3:
                        self.vel_x = -self.vel_x
                        self.facing_right = False
                elif player.rect.centerx > self.rect.centerx and self.vel_x < 0:
                    if random.random() < 0.3:
                        self.vel_x = self.speed
                        self.facing_right = True
        
        self.rect.x += self.vel_x
        
        if self.rect.left < 0:
            self.rect.left = 0
            self.vel_x = -self.vel_x
            self.facing_right = True
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.vel_x = -self.vel_x
            self.facing_right = False
        
        self._check_horizontal_collision(platforms)
        
        self.rect.y += self.vel_y
        
        self.on_ground = False
        self._check_vertical_collision(platforms)
        
        if self.facing_right:
            self.image = self.original_image.copy()
        else:
            self.image = pygame.transform.flip(self.original_image, True, False)
        
        self._update_cooldowns()

    def _check_horizontal_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_x > 0:
                    self.rect.right = platform.rect.left
                elif self.vel_x < 0:
                    self.rect.left = platform.rect.right
                self.vel_x = -self.vel_x
                self.facing_right = self.vel_x > 0

    def _check_vertical_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = platform.rect.bottom
                self.vel_y = 0

    def _update_cooldowns(self):
        expired = []
        for snowball_id, timer in self.hit_cooldown.items():
            timer -= 1
            if timer <= 0:
                expired.append(snowball_id)
            else:
                self.hit_cooldown[snowball_id] = timer
        
        for snowball_id in expired:
            del self.hit_cooldown[snowball_id]
    
    def can_be_hit_by(self, snowball):
        snowball_id = id(snowball)
        return snowball_id not in self.hit_cooldown
    
    def set_hit_cooldown(self, snowball):
        snowball_id = id(snowball)
        self.hit_cooldown[snowball_id] = self.cooldown_time
    
    def take_damage(self, damage=1, snowball=None):
        if snowball and not self.can_be_hit_by(snowball):
            return False
        
        if snowball:
            self.set_hit_cooldown(snowball)
        
        self.health -= damage
        if self.health <= 0:
            self.alive = False
            return True
        return False

    def freeze(self, snowball):
        self.state = EnemyState.FROZEN
        self.frozen_snowball = snowball

    def unfreeze(self):
        if self.state == EnemyState.FROZEN:
            self.state = EnemyState.NORMAL
            self.frozen_snowball = None
            self.ai_timer = 0

    def start_rolling(self, direction):
        if self.state == EnemyState.FROZEN:
            self.state = EnemyState.ROLLING
            self.vel_x = 8 if direction > 0 else -8

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
        if self.enemy_type == EnemyType.BOSS and self.state != EnemyState.FROZEN:
            bar_width = 80
            bar_height = 8
            bar_x = self.rect.centerx - bar_width // 2
            bar_y = self.rect.top - 15
            
            health_ratio = self.health / self.max_health
            
            pygame.draw.rect(screen, (200, 0, 0), (bar_x, bar_y, bar_width, bar_height))
            pygame.draw.rect(screen, (0, 200, 0), (bar_x, bar_y, int(bar_width * health_ratio), bar_height))
            pygame.draw.rect(screen, (255, 255, 255), (bar_x, bar_y, bar_width, bar_height), 1)
