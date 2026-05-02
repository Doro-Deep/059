import pygame
import sys

def check_pygame():
    try:
        pygame.init()
        return True
    except ImportError:
        print("错误：未安装 pygame 库")
        print("请运行: pip install pygame")
        return False

def main():
    if not check_pygame():
        sys.exit(1)
        
    from game import Game
    
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
