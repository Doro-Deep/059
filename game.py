import pygame
import sys
from constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WHITE, BLACK, GRAY,
    DARK_GRAY, TILE_SIZE, COLOR_NAMES, COLOR_CYCLE
)
from player import Player
from level import LevelManager
from entities import TileRenderer, update_animation
from font_utils import render_text, get_text_size

pygame.init()
pygame.font.init()

FONT_SIZE_SMALL = 24
FONT_SIZE_MEDIUM = 36
FONT_SIZE_LARGE = 48
FONT_SIZE_TITLE = 64

class Game:
    STATE_MENU = 0
    STATE_PLAYING = 1
    STATE_PAUSED = 2
    STATE_GAME_OVER = 3
    STATE_LEVEL_COMPLETE = 4
    STATE_VICTORY = 5
    
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("变色史莱姆迷宫")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = Game.STATE_MENU
        
        self.level_manager = LevelManager()
        self.player = None
        self.time_remaining = 0
        self.last_move_result = None
        
        self.map_offset_x = 0
        self.map_offset_y = 0
        
    def init_level(self):
        level = self.level_manager.get_current_level()
        if not level:
            return
            
        start_pos = self.level_manager.get_start_pos()
        if self.player is None:
            self.player = Player(start_pos)
        else:
            self.player.reset(start_pos)
            
        self.time_remaining = self.level_manager.get_time_limit()
        
        map_width = len(level["map"][0]) * TILE_SIZE
        map_height = len(level["map"]) * TILE_SIZE
        self.map_offset_x = (SCREEN_WIDTH - map_width) // 2
        self.map_offset_y = (SCREEN_HEIGHT - map_height) // 2 - 30
        
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            elif event.type == pygame.KEYDOWN:
                if self.state == Game.STATE_MENU:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.start_game()
                        
                elif self.state == Game.STATE_PLAYING:
                    if event.key == pygame.K_SPACE:
                        if self.player and not self.player.is_moving:
                            self.player.switch_color()
                            
                    elif event.key == pygame.K_ESCAPE:
                        self.state = Game.STATE_PAUSED
                        
                    elif event.key in (pygame.K_UP, pygame.K_w):
                        self.try_move('up')
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        self.try_move('down')
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        self.try_move('left')
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.try_move('right')
                        
                elif self.state == Game.STATE_PAUSED:
                    if event.key == pygame.K_ESCAPE:
                        self.state = Game.STATE_PLAYING
                    elif event.key == pygame.K_r:
                        self.restart_level()
                        
                elif self.state == Game.STATE_GAME_OVER:
                    if event.key == pygame.K_r:
                        self.restart_level()
                    elif event.key == pygame.K_ESCAPE:
                        self.state = Game.STATE_MENU
                        
                elif self.state == Game.STATE_LEVEL_COMPLETE:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.next_level()
                        
                elif self.state == Game.STATE_VICTORY:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.level_manager = LevelManager()
                        self.player = None
                        self.state = Game.STATE_MENU
                        
    def try_move(self, direction):
        if not self.player or self.player.is_moving:
            return
            
        level_map = self.level_manager.get_level_map()
        result = self.player.start_move(direction, level_map)
        
        if result:
            self.last_move_result = result
            
    def check_move_result(self):
        if not self.last_move_result:
            return
            
        reason = self.last_move_result.get('reason')
        
        if reason == 'trap_death':
            self.state = Game.STATE_GAME_OVER
        elif reason == 'portal':
            self.state = Game.STATE_LEVEL_COMPLETE
            
        self.last_move_result = None
        
    def update(self, dt):
        update_animation(dt)
        
        if self.state == Game.STATE_PLAYING:
            if self.time_remaining > 0:
                self.time_remaining -= dt
                if self.time_remaining <= 0:
                    self.time_remaining = 0
                    self.state = Game.STATE_GAME_OVER
                    
            if self.player:
                move_status = self.player.update()
                if move_status == 'move_complete':
                    self.check_move_result()
                    
    def render(self):
        self.screen.fill((20, 25, 30))
        
        if self.state == Game.STATE_MENU:
            self.render_menu()
        elif self.state == Game.STATE_PLAYING:
            self.render_game()
        elif self.state == Game.STATE_PAUSED:
            self.render_game()
            self.render_overlay("已暂停", "按 ESC 继续 | 按 R 重试")
        elif self.state == Game.STATE_GAME_OVER:
            self.render_game()
            self.render_overlay("游戏结束！", "按 R 重试 | 按 ESC 返回菜单")
        elif self.state == Game.STATE_LEVEL_COMPLETE:
            self.render_game()
            self.render_overlay("关卡完成！", "按 ENTER 继续下一关")
        elif self.state == Game.STATE_VICTORY:
            self.render_victory()
            
        pygame.display.flip()
        
    def render_menu(self):
        title_text = render_text("变色史莱姆迷宫", FONT_SIZE_TITLE, WHITE, bold=True)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        self.screen.blit(title_text, title_rect)
        
        instructions = [
            "按 方向键 或 WASD 移动",
            "按 空格键 切换颜色",
            "相同颜色可通过对应颜色的门",
            "相同颜色可安全通过对应颜色的陷阱",
            "到达传送门即可通关",
            "",
            "按 ENTER 或 空格 开始游戏"
        ]
        
        y_offset = SCREEN_HEIGHT // 3 + 50
        for line in instructions:
            if line:
                text = render_text(line, FONT_SIZE_SMALL, GRAY)
            else:
                text = render_text("", FONT_SIZE_SMALL, GRAY)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 30
            
        preview_y = y_offset + 40
        color_names = ["红", "绿", "蓝", "黄"]
        for i, (color_name, color_rgb) in enumerate(COLOR_NAMES.items()):
            x = SCREEN_WIDTH // 2 - 120 + i * 80
            pygame.draw.circle(self.screen, color_rgb, (x, preview_y), 15)
            name_text = render_text(color_names[i], FONT_SIZE_SMALL, GRAY)
            name_rect = name_text.get_rect(center=(x, preview_y + 30))
            self.screen.blit(name_text, name_rect)
            
    def render_game(self):
        level_map = self.level_manager.get_level_map()
        if not level_map:
            return
            
        TileRenderer.draw_map(self.screen, level_map, self.map_offset_x, self.map_offset_y)
        
        if self.player:
            self.player.draw(self.screen, self.map_offset_x, self.map_offset_y)
            
        self.render_hud()
        
    def render_hud(self):
        level_name = self.level_manager.get_name()
        text = render_text(level_name, FONT_SIZE_MEDIUM, WHITE)
        self.screen.blit(text, (20, 15))
        
        level_num = f"第 {self.level_manager.get_current_level_number()} / {self.level_manager.get_total_levels()} 关"
        num_text = render_text(level_num, FONT_SIZE_SMALL, GRAY)
        self.screen.blit(num_text, (20, 55))
        
        if self.player:
            color_text = render_text("当前颜色：", FONT_SIZE_MEDIUM, WHITE)
            self.screen.blit(color_text, (SCREEN_WIDTH - 250, 15))
            
            color_rgb = self.player.get_rgb_color()
            pygame.draw.circle(self.screen, color_rgb, (SCREEN_WIDTH - 50, 30), 18)
            
        time_text = render_text(f"剩余时间：{int(self.time_remaining)}s", FONT_SIZE_MEDIUM, WHITE)
        if self.time_remaining < 10:
            time_text = render_text(f"剩余时间：{int(self.time_remaining)}s", FONT_SIZE_MEDIUM, (255, 100, 100))
        self.screen.blit(time_text, (SCREEN_WIDTH // 2 - 80, 15))
        
        hint = self.level_manager.get_hint()
        if hint:
            hint_text = render_text(hint, FONT_SIZE_SMALL, (150, 180, 200))
            hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(hint_text, hint_rect)
            
    def render_overlay(self, title, subtitle):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        title_text = render_text(title, FONT_SIZE_LARGE, WHITE)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(title_text, title_rect)
        
        sub_text = render_text(subtitle, FONT_SIZE_SMALL, GRAY)
        sub_rect = sub_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(sub_text, sub_rect)
        
    def render_victory(self):
        self.screen.fill((20, 25, 30))
        
        title_text = render_text("恭喜通关！", FONT_SIZE_TITLE, (200, 255, 200), bold=True)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title_text, title_rect)
        
        sub_text = render_text("你已完成所有关卡！", FONT_SIZE_MEDIUM, WHITE)
        sub_rect = sub_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(sub_text, sub_rect)
        
        hint_text = render_text("按 ENTER 或 空格 返回主菜单", FONT_SIZE_SMALL, GRAY)
        hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(hint_text, hint_rect)
        
    def start_game(self):
        self.level_manager = LevelManager()
        self.player = None
        self.init_level()
        self.state = Game.STATE_PLAYING
        
    def restart_level(self):
        self.init_level()
        self.state = Game.STATE_PLAYING
        
    def next_level(self):
        if self.level_manager.next_level():
            self.init_level()
            self.state = Game.STATE_PLAYING
        else:
            self.state = Game.STATE_VICTORY
            
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            
            self.handle_input()
            self.update(dt)
            self.render()
            
        pygame.quit()
        sys.exit()
