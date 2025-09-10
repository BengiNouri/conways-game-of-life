"""
Conway's Game of Life - Classic Patterns

This module contains a collection of famous and interesting patterns
for Conway's Game of Life, including oscillators, spaceships, and still lifes.
"""

from typing import List, Tuple, Dict

# Pattern coordinates are (x, y) tuples representing living cells
PatternType = List[Tuple[int, int]]

# Still lifes (patterns that don't change)
BLOCK: PatternType = [
    (0, 0), (1, 0),
    (0, 1), (1, 1)
]

BEEHIVE: PatternType = [
    (1, 0), (2, 0),
    (0, 1), (3, 1),
    (1, 2), (2, 2)
]

LOAF: PatternType = [
    (1, 0), (2, 0),
    (0, 1), (3, 1),
    (1, 2), (3, 2),
    (2, 3)
]

BOAT: PatternType = [
    (0, 0), (1, 0),
    (0, 1), (2, 1),
    (1, 2)
]

TUB: PatternType = [
    (1, 0),
    (0, 1), (2, 1),
    (1, 2)
]

# Oscillators (patterns that repeat)
BLINKER: PatternType = [
    (0, 1), (1, 1), (2, 1)
]

TOAD: PatternType = [
    (1, 1), (2, 1), (3, 1),
    (0, 2), (1, 2), (2, 2)
]

BEACON: PatternType = [
    (0, 0), (1, 0),
    (0, 1), (1, 1),
    (2, 2), (3, 2),
    (2, 3), (3, 3)
]

PULSAR: PatternType = [
    # Top half
    (2, 0), (3, 0), (4, 0), (8, 0), (9, 0), (10, 0),
    (0, 2), (5, 2), (7, 2), (12, 2),
    (0, 3), (5, 3), (7, 3), (12, 3),
    (0, 4), (5, 4), (7, 4), (12, 4),
    (2, 5), (3, 5), (4, 5), (8, 5), (9, 5), (10, 5),
    # Bottom half (mirror)
    (2, 7), (3, 7), (4, 7), (8, 7), (9, 7), (10, 7),
    (0, 8), (5, 8), (7, 8), (12, 8),
    (0, 9), (5, 9), (7, 9), (12, 9),
    (0, 10), (5, 10), (7, 10), (12, 10),
    (2, 12), (3, 12), (4, 12), (8, 12), (9, 12), (10, 12)
]

# Spaceships (patterns that move)
GLIDER: PatternType = [
    (1, 0),
    (2, 1),
    (0, 2), (1, 2), (2, 2)
]

LIGHTWEIGHT_SPACESHIP: PatternType = [
    (0, 1), (3, 1),
    (4, 2),
    (0, 3), (4, 3),
    (1, 4), (2, 4), (3, 4), (4, 4)
]

MIDDLEWEIGHT_SPACESHIP: PatternType = [
    (2, 0),
    (0, 1), (4, 1),
    (5, 2),
    (0, 3), (5, 3),
    (1, 4), (2, 4), (3, 4), (4, 4), (5, 4)
]

HEAVYWEIGHT_SPACESHIP: PatternType = [
    (2, 0), (3, 0),
    (0, 1), (5, 1),
    (6, 2),
    (0, 3), (6, 3),
    (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4)
]

# Methuselahs (small patterns that take a long time to stabilize)
R_PENTOMINO: PatternType = [
    (1, 0), (2, 0),
    (0, 1), (1, 1),
    (1, 2)
]

DIEHARD: PatternType = [
    (6, 0),
    (0, 1), (1, 1),
    (1, 2), (5, 2), (6, 2), (7, 2)
]

ACORN: PatternType = [
    (1, 0),
    (3, 1),
    (0, 2), (1, 2), (4, 2), (5, 2), (6, 2)
]

# Guns (patterns that generate other patterns)
GOSPER_GLIDER_GUN: PatternType = [
    # Left square
    (0, 4), (0, 5), (1, 4), (1, 5),
    # Left barrel
    (10, 4), (10, 5), (10, 6), (11, 3), (11, 7), (12, 2), (12, 8),
    (13, 2), (13, 8), (14, 5), (15, 3), (15, 7), (16, 4), (16, 5), (16, 6), (17, 5),
    # Right part
    (20, 2), (20, 3), (20, 4), (21, 2), (21, 3), (21, 4), (22, 1), (22, 5),
    (24, 0), (24, 1), (24, 5), (24, 6),
    # Right square
    (34, 2), (34, 3), (35, 2), (35, 3)
]

# More interesting patterns
PENTADECATHLON: PatternType = [
    (4, 1), (5, 1),
    (3, 2), (6, 2),
    (3, 3), (6, 3),
    (3, 4), (6, 4),
    (4, 5), (5, 5),
    (4, 7), (5, 7),
    (3, 8), (6, 8),
    (3, 9), (6, 9),
    (3, 10), (6, 10),
    (4, 11), (5, 11)
]

GLIDER_GUN_SMALL: PatternType = [
    (0, 2), (1, 2), (10, 2), (11, 2), (24, 2),
    (2, 3), (9, 3), (11, 3), (23, 3), (25, 3),
    (12, 4), (22, 4), (26, 4),
    (3, 5), (8, 5), (12, 5), (22, 5), (26, 5),
    (2, 6), (3, 6), (4, 6), (7, 6), (8, 6), (9, 6), (12, 6), (21, 6), (22, 6),
    (1, 7), (5, 7), (7, 7), (9, 7), (11, 7), (21, 7), (22, 7),
    (0, 8), (1, 8), (6, 8), (10, 8), (21, 8),
    (6, 9), (24, 9)
]

# Pattern dictionary for easy access
PATTERNS: Dict[str, PatternType] = {
    # Still lifes
    'block': BLOCK,
    'beehive': BEEHIVE,
    'loaf': LOAF,
    'boat': BOAT,
    'tub': TUB,
    
    # Oscillators
    'blinker': BLINKER,
    'toad': TOAD,
    'beacon': BEACON,
    'pulsar': PULSAR,
    'pentadecathlon': PENTADECATHLON,
    
    # Spaceships
    'glider': GLIDER,
    'lightweight_spaceship': LIGHTWEIGHT_SPACESHIP,
    'middleweight_spaceship': MIDDLEWEIGHT_SPACESHIP,
    'heavyweight_spaceship': HEAVYWEIGHT_SPACESHIP,
    
    # Methuselahs
    'r_pentomino': R_PENTOMINO,
    'diehard': DIEHARD,
    'acorn': ACORN,
    
    # Guns
    'gosper_glider_gun': GOSPER_GLIDER_GUN,
    'glider_gun_small': GLIDER_GUN_SMALL
}

# Pattern descriptions for reference
PATTERN_DESCRIPTIONS: Dict[str, str] = {
    'block': 'A 2x2 still life that never changes',
    'beehive': 'A hexagonal still life shape',
    'loaf': 'An asymmetric still life pattern',
    'boat': 'A small still life resembling a boat',
    'tub': 'A simple 3x3 still life with a hole in the center',
    
    'blinker': 'The simplest oscillator, period 2',
    'toad': 'A period-2 oscillator that flips back and forth',
    'beacon': 'A period-2 oscillator with blinking corners',
    'pulsar': 'A period-3 oscillator, one of the most common',
    'pentadecathlon': 'A period-15 oscillator',
    
    'glider': 'The smallest spaceship, moves diagonally',
    'lightweight_spaceship': 'A period-4 spaceship moving horizontally',
    'middleweight_spaceship': 'A larger period-4 spaceship',
    'heavyweight_spaceship': 'The largest common spaceship',
    
    'r_pentomino': 'A methuselah that evolves for 1103 generations',
    'diehard': 'Dies out after exactly 130 generations',
    'acorn': 'Takes 5206 generations to stabilize',
    
    'gosper_glider_gun': 'The first discovered glider gun, period 30',
    'glider_gun_small': 'A smaller glider gun variant'
}


def get_pattern_info(pattern_name: str) -> str:
    """
    Get description for a pattern.
    
    Args:
        pattern_name: Name of the pattern
        
    Returns:
        Description string or empty string if not found
    """
    return PATTERN_DESCRIPTIONS.get(pattern_name, '')


def get_pattern_size(pattern: PatternType) -> Tuple[int, int]:
    """
    Get the bounding box size of a pattern.
    
    Args:
        pattern: List of (x, y) coordinates
        
    Returns:
        (width, height) tuple
    """
    if not pattern:
        return (0, 0)
    
    min_x = min(x for x, y in pattern)
    max_x = max(x for x, y in pattern)
    min_y = min(y for x, y in pattern)
    max_y = max(y for x, y in pattern)
    
    return (max_x - min_x + 1, max_y - min_y + 1)


def center_pattern(pattern: PatternType, grid_width: int, grid_height: int) -> PatternType:
    """
    Center a pattern in a grid of given dimensions.
    
    Args:
        pattern: List of (x, y) coordinates
        grid_width: Target grid width
        grid_height: Target grid height
        
    Returns:
        New pattern with centered coordinates
    """
    if not pattern:
        return pattern
    
    pattern_width, pattern_height = get_pattern_size(pattern)
    offset_x = (grid_width - pattern_width) // 2
    offset_y = (grid_height - pattern_height) // 2
    
    min_x = min(x for x, y in pattern)
    min_y = min(y for x, y in pattern)
    
    return [(x - min_x + offset_x, y - min_y + offset_y) for x, y in pattern]
