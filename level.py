import pygame
import random
from config import *
from platform import Platform
from enemy import Enemy, EnemyType
from item import Item, ItemType

class Level:
    def __init__(self, game, level_index=0):
        self.game = game
        self.level_index = level_index
        self.max_levels = len(LEVELS)
        
        self.platforms = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        
        self.enemies_killed = 0
        self.total_enemies = 0
        self.boss_level = False
        
        self.level_complete = False
        self.level_complete_timer = 0
        self.level_complete_delay = 120
        
        self.name = ""
        
        self._load_level(self.level_index)

    def _load_level(self, index):
        if index >= len(LEVELS):
            index = 0
        
        level_data = LEVELS[index]
        self.name = level_data['name']
        self.boss_level = level_data['boss']
        self.total_enemies = level_data['enemies']
        self.enemies_killed = 0
        self.level_complete = False
        self.level_complete_timer = 0
        
        self.platforms.empty()
        self.enemies.empty()
        self.items.empty()
        
        for plat_data in level_data['platforms']:
            x, y, w, h = plat_data
            is_ground = (y == 550)
            platform = Platform(x, y, w, h, is_ground=is_ground)
            self.platforms.add(platform)
        
        self._spawn_enemies()

    def _spawn_enemies(self):
        for _ in range(self.total_enemies):
            if self.boss_level:
                x = SCREEN_WIDTH - 200
                y = SCREEN_HEIGHT - 200
                enemy = Enemy(self.game, x, y, EnemyType.BOSS)
            else:
                x = random.randint(100, SCREEN_WIDTH - 150)
                y = random.randint(100, SCREEN_HEIGHT - 200)
                enemy = Enemy(self.game, x, y, EnemyType.NORMAL)
            
            self.enemies.add(enemy)

    def spawn_item(self, x, y):
        if random.random() < 0.4:
            item_type = Item.get_random_type()
            item = Item(x, y, item_type)
            self.items.add(item)

    def update(self, player):
        for platform in self.platforms:
            pass
        
        for enemy in self.enemies:
            enemy.update(self.platforms, player)
        
        for item in self.items:
            item.update(self.platforms)
        
        self._check_item_collisions(player)
        self._check_enemy_deaths()
        
        if len(self.enemies) == 0 and not self.level_complete:
            self.level_complete = True
            self.level_complete_timer = 0
        
        if self.level_complete:
            self.level_complete_timer += 1
            if self.level_complete_timer >= self.level_complete_delay:
                return True
        
        return False

    def _check_item_collisions(self, player):
        items_to_remove = []
        for item in self.items:
            if player.rect.colliderect(item.rect):
                message = item.apply_effect(player)
                if message:
                    self.game.show_message(message)
                items_to_remove.append(item)
        
        for item in items_to_remove:
            item.alive = False
            self.items.remove(item)

    def _check_enemy_deaths(self):
        enemies_to_remove = []
        snowballs_to_clean = []
        
        for enemy in self.enemies:
            if not enemy.alive:
                self.enemies_killed += 1
                self.game.player.add_score(enemy.points)
                
                if enemy.frozen_snowball:
                    snowballs_to_clean.append(enemy.frozen_snowball)
                
                x = enemy.rect.centerx - 12
                y = enemy.rect.centery
                self.spawn_item(x, y)
                
                enemies_to_remove.append(enemy)
        
        for enemy in enemies_to_remove:
            self.enemies.remove(enemy)
        
        for snowball in snowballs_to_clean:
            if snowball.alive:
                snowball.wrapped_enemy = None
                snowball.alive = False

    def next_level(self):
        self.level_index += 1
        if self.level_index >= self.max_levels:
            return False
        self._load_level(self.level_index)
        return True

    def restart_level(self):
        self._load_level(self.level_index)

    def is_level_complete(self):
        return self.level_complete and self.level_complete_timer >= self.level_complete_delay

    def get_remaining_enemies(self):
        return len(self.enemies)

    def draw(self, screen):
        for platform in self.platforms:
            platform.draw(screen)
        
        for item in self.items:
            item.draw(screen)
        
        for enemy in self.enemies:
            enemy.draw(screen)
        
        self._draw_hud(screen)

    def _get_chinese_font(self, size):
        font_names = ['microsoftyahei', 'simhei', 'simsun', 'msyh', 'meiryo', 'msgothic']
        for font_name in font_names:
            try:
                return pygame.font.SysFont(font_name, size)
            except:
                continue
        return pygame.font.Font(None, size)

    def _draw_hud(self, screen):
        font = self._get_chinese_font(36)
        
        level_text = font.render(f"关卡: {self.name}", True, WHITE)
        screen.blit(level_text, (10, 10))
        
        enemies_text = font.render(f"剩余敌人: {self.get_remaining_enemies()}", True, WHITE)
        screen.blit(enemies_text, (10, 50))
        
        if self.level_complete:
            complete_font = self._get_chinese_font(72)
            complete_text = complete_font.render("关卡通关!", True, YELLOW)
            text_rect = complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            screen.blit(complete_text, text_rect)
            
            if self.level_complete_timer % 30 < 15:
                next_text = font.render("按任意键继续", True, WHITE)
                next_rect = next_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
                screen.blit(next_text, next_rect)
