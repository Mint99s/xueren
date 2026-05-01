import pygame
import os
from config import *

class Player(pygame.sprite.Sprite):
    def __init__(self, game):
        super().__init__()
        self.game = game
        
        assets_path = os.path.join(os.path.dirname(__file__), 'assets', 'images')
        self.image = pygame.image.load(os.path.join(assets_path, 'player.png')).convert_alpha()
        self.original_image = self.image.copy()
        self.rect = self.image.get_rect()
        
        self.rect.x = 100
        self.rect.y = SCREEN_HEIGHT - 150
        
        self.vel_x = 0
        self.vel_y = 0
        
        self.on_ground = False
        
        self.facing_right = True
        
        self.health = 3
        self.max_health = 3
        
        self.score = 0
        
        self.shoot_cooldown = 0
        self.shoot_delay = 15
        
        self.invincible = 0
        self.invincible_time = 60
        
        self.speed_boost = 0
        self.power_boost = 0
        
        self.alive = True

    def update(self, platforms):
        if self.invincible > 0:
            self.invincible -= 1
        
        if self.speed_boost > 0:
            self.speed_boost -= 1
        
        if self.power_boost > 0:
            self.power_boost -= 1
        
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
        
        self.vel_y += GRAVITY
        
        if self.vel_y > 15:
            self.vel_y = 15
        
        keys = pygame.key.get_pressed()
        current_speed = PLAYER_SPEED * 1.5 if self.speed_boost > 0 else PLAYER_SPEED
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -current_speed
            self.facing_right = False
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = current_speed
            self.facing_right = True
        else:
            self.vel_x = 0
        
        if (keys[pygame.K_UP] or keys[pygame.K_w] or keys[pygame.K_SPACE]) and self.on_ground:
            self.vel_y = JUMP_FORCE
            self.on_ground = False
        
        self.rect.x += self.vel_x
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        
        self._check_horizontal_collision(platforms)
        
        self.rect.y += self.vel_y
        
        self.on_ground = False
        self._check_vertical_collision(platforms)
        
        if self.facing_right:
            self.image = self.original_image.copy()
        else:
            self.image = pygame.transform.flip(self.original_image, True, False)
        
        if self.invincible > 0 and self.invincible % 10 < 5:
            self.image.set_alpha(128)
        else:
            self.image.set_alpha(255)

    def _check_horizontal_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_x > 0:
                    self.rect.right = platform.rect.left
                elif self.vel_x < 0:
                    self.rect.left = platform.rect.right
                self.vel_x = 0

    def _check_vertical_collision(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = platform.rect.bottom
                self.vel_y = 0

    def shoot(self, snowballs):
        if self.shoot_cooldown <= 0:
            from snowball import Snowball
            snowball = Snowball(
                self.rect.centerx + (20 if self.facing_right else -20),
                self.rect.centery,
                self.facing_right,
                is_bigger=self.power_boost > 0
            )
            snowballs.add(snowball)
            self.shoot_cooldown = self.shoot_delay
            return True
        return False

    def take_damage(self):
        if self.invincible <= 0:
            self.health -= 1
            self.invincible = self.invincible_time
            if self.health <= 0:
                self.alive = False
            return True
        return False

    def heal(self, amount=1):
        self.health = min(self.health + amount, self.max_health)

    def add_score(self, points):
        self.score += points

    def get_speed_boost(self, duration=300):
        self.speed_boost = duration

    def get_power_boost(self, duration=300):
        self.power_boost = duration

    def draw(self, screen):
        screen.blit(self.image, self.rect)
