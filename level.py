from constants import (
    TILE_EMPTY, TILE_WALL, TILE_PLAYER_START, TILE_PORTAL,
    TILE_GATE_RED, TILE_GATE_GREEN, TILE_GATE_BLUE, TILE_GATE_YELLOW,
    TILE_TRAP_RED, TILE_TRAP_GREEN, TILE_TRAP_BLUE, TILE_TRAP_YELLOW
)

LEVELS = [
    {
        "name": "第一关：初识颜色",
        "time_limit": 60,
        "hint": "按空格键切换颜色，只有相同颜色才能通过机关门",
        "map": [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 10, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        "start_pos": (2, 2)
    },
    {
        "name": "第二关：双色之门",
        "time_limit": 90,
        "hint": "你需要通过两种不同颜色的门才能到达传送门",
        "map": [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
            [1, 0, 2, 0, 0, 10, 0, 0, 11, 0, 0, 1],
            [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 3, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        "start_pos": (2, 2)
    },
    {
        "name": "第三关：危险陷阱",
        "time_limit": 120,
        "hint": "警告：陷阱！只有相同颜色才能安全通过",
        "map": [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 2, 0, 20, 0, 21, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 22, 0, 12, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        "start_pos": (2, 2)
    },
    {
        "name": "第四关：三色迷宫",
        "time_limit": 150,
        "hint": "找到正确的路线穿过迷宫",
        "map": [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1],
            [1, 0, 2, 0, 10, 0, 0, 0, 0, 1, 0, 3, 0, 1],
            [1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1],
            [1, 1, 1, 0, 1, 0, 1, 0, 0, 11, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
            [1, 0, 20, 0, 0, 0, 0, 0, 0, 1, 0, 12, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        "start_pos": (2, 2)
    },
    {
        "name": "第五关：终极挑战",
        "time_limit": 180,
        "hint": "四种颜色，多重陷阱，时间紧迫！",
        "map": [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
            [1, 0, 2, 0, 0, 10, 0, 20, 0, 0, 1, 0, 0, 3, 0, 1],
            [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 13, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 21, 0, 0, 11, 0, 22, 0, 0, 12, 0, 23, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ],
        "start_pos": (2, 2)
    }
]

class LevelManager:
    def __init__(self):
        self.current_level_index = 0
        self.levels = LEVELS
        
    def get_current_level(self):
        if self.current_level_index < len(self.levels):
            return self.levels[self.current_level_index]
        return None
        
    def get_level_map(self):
        level = self.get_current_level()
        if level:
            return level["map"]
        return None
        
    def get_start_pos(self):
        level = self.get_current_level()
        if level:
            return level["start_pos"]
        return (0, 0)
        
    def get_time_limit(self):
        level = self.get_current_level()
        if level:
            return level["time_limit"]
        return 60
        
    def get_name(self):
        level = self.get_current_level()
        if level:
            return level["name"]
        return ""
        
    def get_hint(self):
        level = self.get_current_level()
        if level:
            return level["hint"]
        return ""
        
    def next_level(self):
        self.current_level_index += 1
        return self.current_level_index < len(self.levels)
        
    def has_more_levels(self):
        return self.current_level_index < len(self.levels)
        
    def restart_level(self):
        pass
        
    def get_total_levels(self):
        return len(self.levels)
        
    def get_current_level_number(self):
        return self.current_level_index + 1
