import pygame
import os

pygame.init()

ASSETS_DIR = os.path.join(os.path.dirname(__file__), 'assets', 'images')
os.makedirs(ASSETS_DIR, exist_ok=True)

def draw_player():
    surface = pygame.Surface((48, 64), pygame.SRCALPHA)
    
    pygame.draw.ellipse(surface, (255, 255, 255), (8, 24, 32, 36))
    pygame.draw.ellipse(surface, (240, 240, 240), (8, 24, 32, 36), 2)
    
    pygame.draw.ellipse(surface, (255, 255, 255), (12, 8, 24, 24))
    pygame.draw.ellipse(surface, (240, 240, 240), (12, 8, 24, 24), 2)
    
    pygame.draw.circle(surface, (0, 0, 0), (18, 16), 3)
    pygame.draw.circle(surface, (0, 0, 0), (30, 16), 3)
    pygame.draw.circle(surface, (255, 255, 255), (19, 15), 1)
    pygame.draw.circle(surface, (255, 255, 255), (31, 15), 1)
    
    pygame.draw.circle(surface, (255, 165, 0), (24, 22), 3)
    
    pygame.draw.rect(surface, (139, 69, 19), (20, 0, 8, 10))
    pygame.draw.rect(surface, (139, 69, 19), (16, 10, 16, 4))
    
    pygame.draw.circle(surface, (0, 0, 0), (24, 40), 3)
    pygame.draw.circle(surface, (0, 0, 0), (24, 48), 3)
    
    pygame.draw.ellipse(surface, (0, 128, 255), (2, 32, 8, 12))
    pygame.draw.ellipse(surface, (0, 128, 255), (38, 32, 8, 12))
    
    pygame.draw.ellipse(surface, (0, 0, 255), (12, 54, 10, 8))
    pygame.draw.ellipse(surface, (0, 0, 255), (26, 54, 10, 8))
    
    return surface

def draw_enemy_normal():
    surface = pygame.Surface((40, 48), pygame.SRCALPHA)
    
    pygame.draw.ellipse(surface, (50, 150, 50), (8, 20, 24, 28))
    pygame.draw.ellipse(surface, (40, 120, 40), (8, 20, 24, 28), 2)
    
    pygame.draw.ellipse(surface, (50, 150, 50), (10, 4, 20, 20))
    pygame.draw.ellipse(surface, (40, 120, 40), (10, 4, 20, 20), 2)
    
    pygame.draw.circle(surface, (255, 255, 255), (16, 12), 4)
    pygame.draw.circle(surface, (255, 255, 255), (24, 12), 4)
    pygame.draw.circle(surface, (0, 0, 0), (17, 13), 2)
    pygame.draw.circle(surface, (0, 0, 0), (25, 13), 2)
    
    pygame.draw.rect(surface, (50, 150, 50), (2, 8, 6, 12))
    pygame.draw.rect(surface, (50, 150, 50), (32, 8, 6, 12))
    
    pygame.draw.ellipse(surface, (80, 60, 40), (10, 44, 8, 6))
    pygame.draw.ellipse(surface, (80, 60, 40), (22, 44, 8, 6))
    
    return surface

def draw_enemy_boss():
    surface = pygame.Surface((96, 112), pygame.SRCALPHA)
    
    pygame.draw.ellipse(surface, (200, 50, 50), (16, 50, 64, 62))
    pygame.draw.ellipse(surface, (160, 40, 40), (16, 50, 64, 62), 3)
    
    pygame.draw.ellipse(surface, (200, 50, 50), (24, 10, 48, 48))
    pygame.draw.ellipse(surface, (160, 40, 40), (24, 10, 48, 48), 3)
    
    pygame.draw.polygon(surface, (50, 50, 50), [(32, 10), (40, -5), (48, 10)])
    pygame.draw.polygon(surface, (50, 50, 50), [(48, 10), (56, -5), (64, 10)])
    
    pygame.draw.ellipse(surface, (255, 255, 0), (32, 28, 12, 12))
    pygame.draw.ellipse(surface, (255, 255, 0), (52, 28, 12, 12))
    pygame.draw.circle(surface, (0, 0, 0), (38, 34), 4)
    pygame.draw.circle(surface, (0, 0, 0), (58, 34), 4)
    
    pygame.draw.ellipse(surface, (0, 0, 0), (36, 44, 24, 10))
    pygame.draw.rect(surface, (255, 255, 255), (40, 44, 4, 6))
    pygame.draw.rect(surface, (255, 255, 255), (48, 44, 4, 6))
    pygame.draw.rect(surface, (255, 255, 255), (52, 44, 4, 6))
    
    pygame.draw.ellipse(surface, (200, 50, 50), (0, 60, 20, 40))
    pygame.draw.ellipse(surface, (200, 50, 50), (76, 60, 20, 40))
    
    pygame.draw.ellipse(surface, (100, 30, 30), (24, 108, 20, 12))
    pygame.draw.ellipse(surface, (100, 30, 30), (52, 108, 20, 12))
    
    return surface

def draw_snowball_small():
    surface = pygame.Surface((20, 20), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (255, 255, 255), (2, 2, 16, 16))
    pygame.draw.ellipse(surface, (200, 220, 240), (2, 2, 16, 16), 2)
    pygame.draw.ellipse(surface, (230, 240, 250), (6, 6, 6, 6))
    return surface

def draw_snowball_medium():
    surface = pygame.Surface((36, 36), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (255, 255, 255), (4, 4, 28, 28))
    pygame.draw.ellipse(surface, (200, 220, 240), (4, 4, 28, 28), 2)
    pygame.draw.ellipse(surface, (230, 240, 250), (10, 10, 10, 10))
    return surface

def draw_snowball_large():
    surface = pygame.Surface((52, 52), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (255, 255, 255), (6, 6, 40, 40))
    pygame.draw.ellipse(surface, (200, 220, 240), (6, 6, 40, 40), 2)
    pygame.draw.ellipse(surface, (230, 240, 250), (14, 14, 14, 14))
    return surface

def draw_platform():
    surface = pygame.Surface((200, 20), pygame.SRCALPHA)
    pygame.draw.rect(surface, (200, 220, 255), (0, 0, 200, 20))
    pygame.draw.rect(surface, (150, 180, 220), (0, 0, 200, 4))
    pygame.draw.rect(surface, (180, 200, 240), (0, 4, 200, 2))
    for i in range(0, 200, 20):
        pygame.draw.ellipse(surface, (220, 235, 255), (i + 2, 2, 8, 6))
    return surface

def draw_ground():
    surface = pygame.Surface((800, 50), pygame.SRCALPHA)
    pygame.draw.rect(surface, (180, 200, 230), (0, 0, 800, 50))
    pygame.draw.rect(surface, (150, 170, 200), (0, 0, 800, 8))
    pygame.draw.rect(surface, (200, 210, 240), (0, 8, 800, 4))
    for i in range(0, 800, 40):
        pygame.draw.ellipse(surface, (210, 225, 245), (i + 5, 4, 15, 10))
    return surface

def draw_item_health():
    surface = pygame.Surface((24, 24), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (255, 100, 100), (4, 4, 16, 16))
    pygame.draw.ellipse(surface, (200, 50, 50), (4, 4, 16, 16), 2)
    pygame.draw.ellipse(surface, (255, 200, 200), (8, 8, 6, 6))
    pygame.draw.rect(surface, (255, 255, 255), (10, 6, 4, 12))
    pygame.draw.rect(surface, (255, 255, 255), (6, 10, 12, 4))
    return surface

def draw_item_speed():
    surface = pygame.Surface((24, 24), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (100, 255, 100), (4, 4, 16, 16))
    pygame.draw.ellipse(surface, (50, 200, 50), (4, 4, 16, 16), 2)
    pygame.draw.ellipse(surface, (200, 255, 200), (8, 8, 6, 6))
    pygame.draw.polygon(surface, (255, 255, 255), [(16, 6), (16, 18), (8, 12)])
    return surface

def draw_item_power():
    surface = pygame.Surface((24, 24), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (100, 100, 255), (4, 4, 16, 16))
    pygame.draw.ellipse(surface, (50, 50, 200), (4, 4, 16, 16), 2)
    pygame.draw.ellipse(surface, (200, 200, 255), (8, 8, 6, 6))
    pygame.draw.polygon(surface, (255, 255, 255), [(12, 4), (14, 10), (18, 10), (15, 14), (16, 20), (12, 16), (8, 20), (9, 14), (6, 10), (10, 10)])
    return surface

def draw_item_score():
    surface = pygame.Surface((24, 24), pygame.SRCALPHA)
    pygame.draw.ellipse(surface, (255, 215, 0), (4, 4, 16, 16))
    pygame.draw.ellipse(surface, (218, 165, 32), (4, 4, 16, 16), 2)
    pygame.draw.ellipse(surface, (255, 248, 220), (8, 8, 6, 6))
    pygame.draw.polygon(surface, (255, 255, 255), [(12, 6), (14, 10), (18, 10), (15, 14), (16, 18), (12, 15), (8, 18), (9, 14), (6, 10), (10, 10)])
    return surface

def main():
    print("生成游戏素材中...")
    
    pygame.image.save(draw_player(), os.path.join(ASSETS_DIR, 'player.png'))
    pygame.image.save(draw_enemy_normal(), os.path.join(ASSETS_DIR, 'enemy_normal.png'))
    pygame.image.save(draw_enemy_boss(), os.path.join(ASSETS_DIR, 'enemy_boss.png'))
    pygame.image.save(draw_snowball_small(), os.path.join(ASSETS_DIR, 'snowball_small.png'))
    pygame.image.save(draw_snowball_medium(), os.path.join(ASSETS_DIR, 'snowball_medium.png'))
    pygame.image.save(draw_snowball_large(), os.path.join(ASSETS_DIR, 'snowball_large.png'))
    pygame.image.save(draw_platform(), os.path.join(ASSETS_DIR, 'platform.png'))
    pygame.image.save(draw_ground(), os.path.join(ASSETS_DIR, 'ground.png'))
    pygame.image.save(draw_item_health(), os.path.join(ASSETS_DIR, 'item_health.png'))
    pygame.image.save(draw_item_speed(), os.path.join(ASSETS_DIR, 'item_speed.png'))
    pygame.image.save(draw_item_power(), os.path.join(ASSETS_DIR, 'item_power.png'))
    pygame.image.save(draw_item_score(), os.path.join(ASSETS_DIR, 'item_score.png'))
    
    print(f"素材已生成到: {ASSETS_DIR}")
    
    pygame.quit()

if __name__ == '__main__':
    main()
