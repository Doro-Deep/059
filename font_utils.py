import pygame
import os
import sys

COMMON_CN_FONTS = [
    ("microsoftyahei", "Microsoft YaHei"),
    ("simhei", "SimHei"),
    ("simsun", "SimSun"),
    ("msyh", "Microsoft YaHei"),
    ("simkai", "KaiTi"),
    ("simfang", "FangSong"),
]

_cached_fonts = {}

def get_system_cn_font():
    fonts = pygame.font.get_fonts()
    
    for font_id, font_name in COMMON_CN_FONTS:
        if font_id.lower() in fonts:
            try:
                test_font = pygame.font.SysFont(font_name, 24)
                return font_name
            except:
                continue
                
    return None

def create_font(size, bold=False):
    global _cached_fonts
    
    cache_key = (size, bold)
    if cache_key in _cached_fonts:
        return _cached_fonts[cache_key]
    
    font = None
    
    cn_font_name = get_system_cn_font()
    
    if cn_font_name:
        try:
            font = pygame.font.SysFont(cn_font_name, size, bold)
        except:
            font = None
    
    if font is None:
        try:
            if sys.platform == "win32":
                font_paths = [
                    "C:/Windows/Fonts/msyh.ttc",
                    "C:/Windows/Fonts/simhei.ttf",
                    "C:/Windows/Fonts/simsun.ttc",
                ]
                for font_path in font_paths:
                    if os.path.exists(font_path):
                        font = pygame.font.Font(font_path, size)
                        if bold:
                            font.set_bold(True)
                        break
        except:
            font = None
    
    if font is None:
        font = pygame.font.Font(None, size)
    
    _cached_fonts[cache_key] = font
    return font

def render_text(text, size, color, bold=False):
    font = create_font(size, bold)
    return font.render(text, True, color)

def get_text_size(text, size):
    font = create_font(size)
    return font.size(text)
