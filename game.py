import pygame
import sys
from config import *
from player import Player
from level import Level
from snowball import Snowball, SnowballState
from enemy import EnemyState
from enum import Enum

class GameState(Enum):
    MENU = 1
    PLAYING = 2
    PAUSED = 3
    GAME_OVER = 4
    VICTORY = 5

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("雪人兄弟 - 横版闯关")
        
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = GameState.MENU
        
        self.player = None
        self.level = None
        self.snowballs = pygame.sprite.Group()
        
        self.message_queue = []
        self.message_font = None
        self.message_duration = 60
        
        self.screen_shake = 0
        
        self._init_fonts()

    def _init_fonts(self):
        font_names = ['microsoftyahei', 'simhei', 'simsun', 'msyh', 'meiryo', 'msgothic']
        self.font_name = None
        
        for font_name in font_names:
            try:
                test_font = pygame.font.SysFont(font_name, 36)
                test_text = test_font.render("测试", True, WHITE)
                self.font_name = font_name
                break
            except:
                continue
        
        self.title_font = self._create_font(72)
        self.hud_font = self._create_font(36)
        self.menu_font = self._create_font(48)
        self.small_font = self._create_font(28)
    
    def _create_font(self, size):
        if self.font_name:
            try:
                return pygame.font.SysFont(self.font_name, size)
            except:
                pass
        return pygame.font.Font(None, size)

    def start_new_game(self):
        self.player = Player(self)
        self.level = Level(self, 0)
        self.snowballs.empty()
        self.message_queue = []
        self.state = GameState.PLAYING

    def reset_current_level(self):
        self.level.restart_level()
        self.snowballs.empty()
        self.player.rect.x = 100
        self.player.rect.y = SCREEN_HEIGHT - 150
        self.player.vel_x = 0
        self.player.vel_y = 0

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if self.state == GameState.MENU:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.start_new_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        self.state = GameState.PAUSED
                    elif event.key == pygame.K_x or event.key == pygame.K_z:
                        if self.player and self.player.alive:
                            self.player.shoot(self.snowballs)
                    
                    if self.level and self.level.is_level_complete():
                        if self.level.next_level():
                            self.reset_current_level()
                        else:
                            self.state = GameState.VICTORY
                
                elif self.state == GameState.PAUSED:
                    if event.key == pygame.K_ESCAPE:
                        self.state = GameState.PLAYING
                    elif event.key == pygame.K_r:
                        self.reset_current_level()
                        self.state = GameState.PLAYING
                
                elif self.state == GameState.GAME_OVER:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.start_new_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                
                elif self.state == GameState.VICTORY:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.start_new_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False

    def update(self):
        if self.state != GameState.PLAYING:
            return
        
        if self.player and self.player.alive:
            self.player.update(self.level.platforms)
        
        if self.level:
            level_complete = self.level.update(self.player)
        
        self._update_snowballs()
        self._check_collisions()
        self._update_messages()
        
        if self.screen_shake > 0:
            self.screen_shake -= 1
        
        if self.player and not self.player.alive:
            self.state = GameState.GAME_OVER

    def _update_snowballs(self):
        snowballs_to_remove = []
        for snowball in self.snowballs:
            snowball.update(self.level.platforms)
            
            if not snowball.alive:
                snowballs_to_remove.append(snowball)
        
        for snowball in snowballs_to_remove:
            self.snowballs.remove(snowball)

    def _check_collisions(self):
        if not self.player or not self.level:
            return
        
        snowball_list = list(self.snowballs)
        enemy_list = list(self.level.enemies)
        
        for snowball in snowball_list:
            if not snowball.alive:
                continue
            
            if snowball.state == SnowballState.FLYING:
                for enemy in enemy_list:
                    if not enemy.alive:
                        continue
                    if enemy.state != EnemyState.FROZEN:
                        if enemy.can_be_hit_by(snowball) and snowball.rect.colliderect(enemy.rect):
                            snowball.hit_enemy(enemy)
            
            elif snowball.state == SnowballState.ROLLING:
                for enemy in enemy_list:
                    if not enemy.alive:
                        continue
                    if enemy.state == EnemyState.FROZEN:
                        continue
                    if snowball.wrapped_enemy is enemy:
                        continue
                    if enemy.can_be_hit_by(snowball) and snowball.rect.colliderect(enemy.rect):
                        damage = snowball.get_collision_damage()
                        if enemy.take_damage(damage, snowball):
                            self.screen_shake = 10
                            self.show_message(f"+{enemy.points} 分!")
        
        for enemy in enemy_list:
            if not enemy.alive:
                continue
            if enemy.state == EnemyState.NORMAL:
                if self.player.rect.colliderect(enemy.rect):
                    if self.player.take_damage():
                        self.show_message("受伤!", RED)
        
        for snowball in snowball_list:
            if not snowball.alive:
                continue
            if snowball.state in [SnowballState.WRAPPED, SnowballState.STATIONARY]:
                if self.player.rect.colliderect(snowball.rect):
                    if self.player.vel_x != 0:
                        direction_right = self.player.facing_right
                        snowball.start_rolling(direction_right)
                        
                        if snowball.wrapped_enemy and snowball.wrapped_enemy.alive:
                            snowball.wrapped_enemy.start_rolling(1 if direction_right else -1)

    def _update_messages(self):
        updated_messages = []
        for msg, color, timer in self.message_queue:
            timer -= 1
            if timer > 0:
                updated_messages.append((msg, color, timer))
        self.message_queue = updated_messages

    def show_message(self, text, color=YELLOW):
        self.message_queue.append((text, color, self.message_duration))

    def draw(self):
        offset_x = 0
        offset_y = 0
        if self.screen_shake > 0:
            import random
            offset_x = random.randint(-self.screen_shake, self.screen_shake)
            offset_y = random.randint(-self.screen_shake, self.screen_shake)
        
        screen_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        screen_surface.fill(SKY_BLUE)
        
        if self.state == GameState.MENU:
            self._draw_menu(screen_surface)
        
        elif self.state == GameState.PLAYING:
            self._draw_game(screen_surface)
        
        elif self.state == GameState.PAUSED:
            self._draw_game(screen_surface)
            self._draw_pause(screen_surface)
        
        elif self.state == GameState.GAME_OVER:
            self._draw_game(screen_surface)
            self._draw_game_over(screen_surface)
        
        elif self.state == GameState.VICTORY:
            self._draw_game(screen_surface)
            self._draw_victory(screen_surface)
        
        if offset_x != 0 or offset_y != 0:
            shaken_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            shaken_surface.fill(SKY_BLUE)
            shaken_surface.blit(screen_surface, (offset_x, offset_y))
            self.screen.blit(shaken_surface, (0, 0))
        else:
            self.screen.blit(screen_surface, (0, 0))
        
        pygame.display.flip()

    def _draw_menu(self, screen):
        title = self.title_font.render("雪人兄弟", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        screen.blit(title, title_rect)
        
        subtitle = self.hud_font.render("横版闯关", True, YELLOW)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 220))
        screen.blit(subtitle, subtitle_rect)
        
        start_text = self.menu_font.render("按 空格/回车 开始游戏", True, WHITE)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, 350))
        screen.blit(start_text, start_rect)
        
        controls_text = self.small_font.render("方向键/WASD: 移动跳跃 | Z/X: 发射雪球", True, GRAY)
        controls_rect = controls_text.get_rect(center=(SCREEN_WIDTH // 2, 450))
        screen.blit(controls_text, controls_rect)
        
        controls2_text = self.small_font.render("靠近雪球推动 | ESC: 暂停", True, GRAY)
        controls2_rect = controls2_text.get_rect(center=(SCREEN_WIDTH // 2, 480))
        screen.blit(controls2_text, controls2_rect)

    def _draw_game(self, screen):
        if self.level:
            self.level.draw(screen)
        
        for snowball in self.snowballs:
            snowball.draw(screen)
        
        if self.player and self.player.alive:
            self.player.draw(screen)
        
        self._draw_hud(screen)
        self._draw_messages(screen)

    def _draw_hud(self, screen):
        if not self.player:
            return
        
        health_text = self.hud_font.render(f"生命: {self.player.health}/{self.player.max_health}", True, WHITE)
        screen.blit(health_text, (10, 90))
        
        score_text = self.hud_font.render(f"分数: {self.player.score}", True, YELLOW)
        screen.blit(score_text, (SCREEN_WIDTH - 200, 10))
        
        if self.player.speed_boost > 0:
            speed_text = self.small_font.render(f"速度提升: {self.player.speed_boost // 60}s", True, GREEN)
            screen.blit(speed_text, (SCREEN_WIDTH - 200, 50))
        
        if self.player.power_boost > 0:
            power_text = self.small_font.render(f"力量提升: {self.player.power_boost // 60}s", True, BLUE)
            screen.blit(power_text, (SCREEN_WIDTH - 200, 80))

    def _draw_messages(self, screen):
        y_offset = SCREEN_HEIGHT // 2 - 100
        for msg, color, timer in self.message_queue:
            alpha = int(255 * (timer / self.message_duration))
            text_surface = self.hud_font.render(msg, True, color)
            text_surface.set_alpha(alpha)
            text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            screen.blit(text_surface, text_rect)
            y_offset += 50

    def _draw_pause(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        pause_text = self.title_font.render("游戏暂停", True, WHITE)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        screen.blit(pause_text, pause_rect)
        
        resume_text = self.menu_font.render("按 ESC 继续", True, YELLOW)
        resume_rect = resume_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        screen.blit(resume_text, resume_rect)
        
        restart_text = self.small_font.render("按 R 重新开始", True, GRAY)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70))
        screen.blit(restart_text, restart_rect)

    def _draw_game_over(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        game_over_text = self.title_font.render("游戏结束", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        screen.blit(game_over_text, game_over_rect)
        
        if self.player:
            final_score_text = self.hud_font.render(f"最终分数: {self.player.score}", True, WHITE)
            final_score_rect = final_score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(final_score_text, final_score_rect)
        
        restart_text = self.menu_font.render("按 空格/回车 重新开始", True, YELLOW)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        screen.blit(restart_text, restart_rect)
        
        quit_text = self.small_font.render("按 ESC 退出", True, GRAY)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 130))
        screen.blit(quit_text, quit_rect)

    def _draw_victory(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(150)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        victory_text = self.title_font.render("恭喜通关!", True, YELLOW)
        victory_rect = victory_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
        screen.blit(victory_text, victory_rect)
        
        if self.player:
            final_score_text = self.hud_font.render(f"最终分数: {self.player.score}", True, WHITE)
            final_score_rect = final_score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(final_score_text, final_score_rect)
        
        restart_text = self.menu_font.render("按 空格/回车 再玩一次", True, GREEN)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        screen.blit(restart_text, restart_rect)

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()
