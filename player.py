import pygame
import math
from constants import (
    COLOR_NAMES, COLOR_CYCLE, TILE_SIZE, MOVE_SPEED,
    TILE_EMPTY, TILE_WALL, TILE_PORTAL,
    GATE_COLOR_MAP, TRAP_COLOR_MAP
)

class Player:
    def __init__(self, start_pos):
        self.grid_x, self.grid_y = start_pos
        self.pixel_x = self.grid_x * TILE_SIZE
        self.pixel_y = self.grid_y * TILE_SIZE
        self.color_index = 0
        self.current_color = COLOR_CYCLE[self.color_index]
        self.is_moving = False
        self.move_target = None
        self.anim_progress = 0
        self.bounce_offset = 0
        self.bounce_direction = 1
        
    def switch_color(self):
        self.color_index = (self.color_index + 1) % len(COLOR_CYCLE)
        self.current_color = COLOR_CYCLE[self.color_index]
        
    def get_color(self):
        return self.current_color
        
    def get_rgb_color(self):
        return COLOR_NAMES[self.current_color]
        
    def start_move(self, direction, level_map):
        if self.is_moving:
            return None
            
        dx, dy = 0, 0
        if direction == 'up':
            dy = -1
        elif direction == 'down':
            dy = 1
        elif direction == 'left':
            dx = -1
        elif direction == 'right':
            dx = 1
            
        if dx == 0 and dy == 0:
            return None
            
        target_x = self.grid_x + dx
        target_y = self.grid_y + dy
        
        result = self.check_movement(target_x, target_y, level_map)
        
        if result['can_move']:
            self.is_moving = True
            self.move_target = (target_x, target_y)
            self.move_start = (self.grid_x, self.grid_y)
            self.anim_progress = 0
            
        return result
        
    def check_movement(self, target_x, target_y, level_map):
        if target_x < 0 or target_y < 0 or target_y >= len(level_map) or target_x >= len(level_map[0]):
            return {'can_move': False, 'reason': 'boundary'}
            
        tile = level_map[target_y][target_x]
        
        if tile == TILE_WALL:
            return {'can_move': False, 'reason': 'wall'}
            
        if tile in GATE_COLOR_MAP:
            gate_color = GATE_COLOR_MAP[tile]
            if gate_color != self.current_color:
                return {'can_move': False, 'reason': 'gate_blocked', 'color': gate_color}
            return {'can_move': True, 'reason': 'gate_pass', 'color': gate_color}
            
        if tile in TRAP_COLOR_MAP:
            trap_color = TRAP_COLOR_MAP[tile]
            if trap_color != self.current_color:
                return {'can_move': True, 'reason': 'trap_death', 'color': trap_color}
            return {'can_move': True, 'reason': 'trap_safe', 'color': trap_color}
            
        if tile == TILE_PORTAL:
            return {'can_move': True, 'reason': 'portal'}
            
        return {'can_move': True, 'reason': 'normal'}
        
    def update(self):
        self.bounce_offset += 0.15 * self.bounce_direction
        if abs(self.bounce_offset) > 3:
            self.bounce_direction *= -1
            
        if self.is_moving and self.move_target:
            self.anim_progress += MOVE_SPEED
            
            if self.anim_progress >= 1.0:
                self.anim_progress = 1.0
                
            start_x, start_y = self.move_start
            target_x, target_y = self.move_target
            
            t = self.anim_progress
            t = t * t * (3 - 2 * t)
            
            self.pixel_x = (start_x + (target_x - start_x) * t) * TILE_SIZE
            self.pixel_y = (start_y + (target_y - start_y) * t) * TILE_SIZE
            
            if self.anim_progress >= 1.0:
                self.grid_x = target_x
                self.grid_y = target_y
                self.is_moving = False
                self.move_target = None
                return 'move_complete'
                
        return None
        
    def draw(self, surface, offset_x=0, offset_y=0):
        x = self.pixel_x + offset_x
        y = self.pixel_y + offset_y + self.bounce_offset
        
        color = self.get_rgb_color()
        
        radius = TILE_SIZE // 2 - 5
        center_x = int(x + TILE_SIZE // 2)
        center_y = int(y + TILE_SIZE // 2)
        
        pygame.draw.ellipse(surface, color, (center_x - radius, center_y - radius + 5, radius * 2, int(radius * 1.7)))
        
        pygame.draw.circle(surface, color, (center_x, center_y - 5), radius)
        
        eye_offset = 6
        eye_radius = 4
        
        pygame.draw.circle(surface, WHITE, (center_x - eye_offset, center_y - 8), eye_radius)
        pygame.draw.circle(surface, WHITE, (center_x + eye_offset, center_y - 8), eye_radius)
        
        pygame.draw.circle(surface, BLACK, (center_x - eye_offset + 1, center_y - 7), 2)
        pygame.draw.circle(surface, BLACK, (center_x + eye_offset + 1, center_y - 7), 2)
        
    def reset(self, start_pos):
        self.grid_x, self.grid_y = start_pos
        self.pixel_x = self.grid_x * TILE_SIZE
        self.pixel_y = self.grid_y * TILE_SIZE
        self.color_index = 0
        self.current_color = COLOR_CYCLE[self.color_index]
        self.is_moving = False
        self.move_target = None
        self.anim_progress = 0
