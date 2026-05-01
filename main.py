import pygame
import os
import sys

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

def check_assets():
    assets_dir = os.path.join(script_dir, 'assets', 'images')
    required_files = [
        'player.png',
        'enemy_normal.png',
        'enemy_boss.png',
        'snowball_small.png',
        'snowball_medium.png',
        'snowball_large.png',
        'platform.png',
        'ground.png',
        'item_health.png',
        'item_speed.png',
        'item_power.png',
        'item_score.png'
    ]
    
    missing_files = []
    for file in required_files:
        file_path = os.path.join(assets_dir, file)
        if not os.path.exists(file_path):
            missing_files.append(file)
    
    return missing_files

def main():
    print("雪人兄弟 - 横版闯关游戏")
    print("=" * 40)
    
    print("检查游戏素材...")
    missing = check_assets()
    
    if missing:
        print(f"发现缺失素材: {len(missing)} 个文件")
        print("正在生成素材...")
        
        try:
            from generate_assets import main as generate_assets
            generate_assets()
            print("素材生成完成!")
        except Exception as e:
            print(f"素材生成失败: {e}")
            print("请检查 pygame 是否正确安装")
            input("按回车键退出...")
            sys.exit(1)
    else:
        print("素材检查通过!")
    
    print("\n游戏控制:")
    print("  - 方向键 或 WASD: 移动和跳跃")
    print("  - Z 或 X 键: 发射雪球")
    print("  - 靠近雪球并按方向键: 推动雪球")
    print("  - ESC 键: 暂停游戏")
    print("\n游戏提示:")
    print("  - 用雪球多次击打敌人可将其包裹成雪球")
    print("  - 推动包裹着敌人的雪球撞击其他敌人")
    print("  - 击败敌人有机会获得道具")
    print("  - 消灭所有敌人即可通关")
    print("=" * 40)
    print("\n正在启动游戏...")
    
    try:
        from game import Game
        game = Game()
        game.run()
    except Exception as e:
        print(f"\n游戏启动失败: {e}")
        import traceback
        traceback.print_exc()
        input("\n按回车键退出...")
        sys.exit(1)

if __name__ == '__main__':
    main()
