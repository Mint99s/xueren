import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TILE_SIZE = 32

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SKY_BLUE = (135, 206, 235)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
GRAY = (128, 128, 128)
BROWN = (139, 69, 19)
BLUE = (0, 0, 255)
PINK = (255, 192, 203)

PLAYER_SPEED = 5
JUMP_FORCE = -15
GRAVITY = 0.8
SNOWBALL_SPEED = 8
ENEMY_SPEED = 2

ITEM_SPEED = 2
ITEM_DURATION = 300

LEVELS = [
    {
        'name': '雪山初遇',
        'enemies': 3,
        'boss': False,
        'platforms': [
            (0, 550, 800, 50),
            (100, 450, 200, 20),
            (500, 450, 200, 20),
            (200, 350, 400, 20),
            (50, 250, 150, 20),
            (600, 250, 150, 20),
            (300, 180, 200, 20),
        ]
    },
    {
        'name': '冰封峡谷',
        'enemies': 5,
        'boss': False,
        'platforms': [
            (0, 550, 800, 50),
            (0, 450, 150, 20),
            (650, 450, 150, 20),
            (200, 380, 150, 20),
            (450, 380, 150, 20),
            (100, 280, 200, 20),
            (500, 280, 200, 20),
            (300, 180, 200, 20),
        ]
    },
    {
        'name': 'Boss: 雪巨人',
        'enemies': 1,
        'boss': True,
        'platforms': [
            (0, 550, 800, 50),
            (100, 450, 150, 20),
            (550, 450, 150, 20),
            (300, 350, 200, 20),
            (50, 250, 100, 20),
            (650, 250, 100, 20),
            (350, 150, 100, 20),
        ]
    }
]
