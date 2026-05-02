import pygame
import math
from constants import (
    WHITE, BLACK, GRAY, DARK_GRAY,
    TILE_SIZE, TILE_EMPTY, TILE_WALL, TILE_PLAYER_START, TILE_PORTAL,
    TILE_GATE_RED, TILE_GATE_GREEN, TILE_GATE_BLUE, TILE_GATE_YELLOW,
    TILE_TRAP_RED, TILE_TRAP_GREEN, TILE_TRAP_BLUE, TILE_TRAP_YELLOW,
    COLOR_NAMES, GATE_COLOR_MAP, TRAP_COLOR_MAP
)

portal_animation_time = 0

def update_animation(dt):
    global portal_animation_time
    portal_animation_time += dt

class TileRenderer:
    @staticmethod
    def draw_tile(surface, tile_type, x, y, offset_x=0, offset_y=0):
        pixel_x = x * TILE_SIZE + offset_x
        pixel_y = y * TILE_SIZE + offset_y
        
        rect = pygame.Rect(pixel_x, pixel_y, TILE_SIZE, TILE_SIZE)
        
        pygame.draw.rect(surface, (30, 35, 40), rect)
        pygame.draw.rect(surface, (40, 45, 50), rect.inflate(-2, -2))
        
        if tile_type == TILE_WALL:
            TileRenderer._draw_wall(surface, pixel_x, pixel_y)
        elif tile_type == TILE_PORTAL:
            TileRenderer._draw_portal(surface, pixel_x, pixel_y)
        elif tile_type in GATE_COLOR_MAP:
            TileRenderer._draw_gate(surface, pixel_x, pixel_y, GATE_COLOR_MAP[tile_type])
        elif tile_type in TRAP_COLOR_MAP:
            TileRenderer._draw_trap(surface, pixel_x, pixel_y, TRAP_COLOR_MAP[tile_type])
            
    @staticmethod
    def _draw_wall(surface, pixel_x, pixel_y):
        rect = pygame.Rect(pixel_x + 2, pixel_y + 2, TILE_SIZE - 4, TILE_SIZE - 4)
        pygame.draw.rect(surface, (70, 75, 80), rect)
        pygame.draw.rect(surface, (50, 55, 60), rect.inflate(-4, -4))
        
        pygame.draw.line(surface, (60, 65, 70), 
                         (pixel_x + 4, pixel_y + TILE_SIZE // 2), 
                         (pixel_x + TILE_SIZE - 4, pixel_y + TILE_SIZE // 2), 2)
        pygame.draw.line(surface, (60, 65, 70), 
                         (pixel_x + TILE_SIZE // 2, pixel_y + 4), 
                         (pixel_x + TILE_SIZE // 2, pixel_y + TILE_SIZE - 4), 2)
        
    @staticmethod
    def _draw_portal(surface, pixel_x, pixel_y):
        center_x = pixel_x + TILE_SIZE // 2
        center_y = pixel_y + TILE_SIZE // 2
        
        pulse = math.sin(portal_animation_time * 3) * 5
        outer_radius = TILE_SIZE // 2 - 4 + pulse
        inner_radius = TILE_SIZE // 4
        
        for i in range(8):
            angle = portal_animation_time * 2 + i * math.pi / 4
            offset_x = math.cos(angle) * 3
            offset_y = math.sin(angle) * 3
            
            color_rot = i * 32
            ring_color = (
                (100 + color_rot) % 255,
                (150 + color_rot) % 255,
                255
            )
            
            pygame.draw.circle(surface, ring_color,
                              (int(center_x + offset_x), int(center_y + offset_y)),
                              int(outer_radius - i * 2), 2)
        
        pygame.draw.circle(surface, (200, 220, 255), (center_x, center_y), inner_radius)
        pygame.draw.circle(surface, (255, 255, 255), (center_x, center_y), inner_radius - 4)
        
    @staticmethod
    def _draw_gate(surface, pixel_x, pixel_y, color_name):
        color = COLOR_NAMES[color_name]
        
        rect = pygame.Rect(pixel_x + 5, pixel_y + 5, TILE_SIZE - 10, TILE_SIZE - 10)
        
        pygame.draw.rect(surface, color, rect, 4)
        
        inner_rect = rect.inflate(-8, -8)
        s = pygame.Surface((inner_rect.width, inner_rect.height), pygame.SRCALPHA)
        s.fill((color[0], color[1], color[2], 100))
        surface.blit(s, (inner_rect.x, inner_rect.y))
        
        center_x = pixel_x + TILE_SIZE // 2
        center_y = pixel_y + TILE_SIZE // 2
        
        pygame.draw.circle(surface, color, (center_x, center_y), 8)
        
        darker = (max(0, color[0] - 50), max(0, color[1] - 50), max(0, color[2] - 50))
        pygame.draw.rect(surface, darker, (center_x - 4, center_y + 5, 8, 12))
        
    @staticmethod
    def _draw_trap(surface, pixel_x, pixel_y, color_name):
        color = COLOR_NAMES[color_name]
        
        center_x = pixel_x + TILE_SIZE // 2
        center_y = pixel_y + TILE_SIZE // 2
        
        pulse = abs(math.sin(portal_animation_time * 4)) * 3
        
        pygame.draw.circle(surface, color, (center_x, center_y), TILE_SIZE // 2 - 8 + int(pulse))
        
        s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        for i in range(6):
            angle = math.radians(i * 60 + portal_animation_time * 60)
            spike_len = TILE_SIZE // 2 - 5
            spike_x = center_x + math.cos(angle) * spike_len
            spike_y = center_y + math.sin(angle) * spike_len
            
            tip_x = center_x + math.cos(angle) * (spike_len + 10)
            tip_y = center_y + math.sin(angle) * (spike_len + 10)
            
            pygame.draw.polygon(s, color + (180,),
                              [(center_x + math.cos(angle - 0.3) * spike_len,
                                center_y + math.sin(angle - 0.3) * spike_len),
                               (tip_x, tip_y),
                               (center_x + math.cos(angle + 0.3) * spike_len,
                                center_y + math.sin(angle + 0.3) * spike_len)])
        surface.blit(s, (0, 0))
        
        darker = (max(0, color[0] - 80), max(0, color[1] - 80), max(0, color[2] - 80))
        pygame.draw.circle(surface, darker, (center_x, center_y), 6)
        
    @staticmethod
    def draw_map(surface, level_map, offset_x=0, offset_y=0):
        for y, row in enumerate(level_map):
            for x, tile in enumerate(row):
                TileRenderer.draw_tile(surface, tile, x, y, offset_x, offset_y)
