"""
Conway's Game of Life - Core Implementation

The Game of Life is a cellular automaton devised by mathematician John Conway.
It consists of a grid of cells which, based on a few mathematical rules,
can live, die or multiply based on the number of living neighboring cells.

Rules:
1. Any live cell with fewer than two live neighbors dies (underpopulation)
2. Any live cell with two or three live neighbors lives on to the next generation
3. Any live cell with more than three live neighbors dies (overpopulation)
4. Any dead cell with exactly three live neighbors becomes a live cell (reproduction)
"""

import copy
from typing import List, Tuple, Set


class GameOfLife:
    """Conway's Game of Life implementation."""
    
    def __init__(self, width: int, height: int):
        """
        Initialize the game grid.
        
        Args:
            width: Width of the grid
            height: Height of the grid
        """
        self.width = width
        self.height = height
        self.grid = [[False for _ in range(width)] for _ in range(height)]
        self.generation = 0
    
    def set_cell(self, x: int, y: int, alive: bool = True):
        """
        Set the state of a cell.
        
        Args:
            x: X coordinate
            y: Y coordinate
            alive: Whether the cell should be alive
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = alive
    
    def get_cell(self, x: int, y: int) -> bool:
        """
        Get the state of a cell.
        
        Args:
            x: X coordinate
            y: Y coordinate
            
        Returns:
            True if cell is alive, False if dead or out of bounds
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return False
    
    def count_neighbors(self, x: int, y: int) -> int:
        """
        Count the number of living neighbors for a given cell.
        
        Args:
            x: X coordinate
            y: Y coordinate
            
        Returns:
            Number of living neighbors (0-8)
        """
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue  # Skip the cell itself
                if self.get_cell(x + dx, y + dy):
                    count += 1
        return count
    
    def next_generation(self):
        """Advance the game by one generation following Conway's rules."""
        new_grid = [[False for _ in range(self.width)] for _ in range(self.height)]
        
        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.count_neighbors(x, y)
                current_cell = self.grid[y][x]
                
                # Apply Conway's rules
                if current_cell:  # Cell is alive
                    if neighbors == 2 or neighbors == 3:
                        new_grid[y][x] = True  # Cell survives
                    # else: Cell dies (underpopulation or overpopulation)
                else:  # Cell is dead
                    if neighbors == 3:
                        new_grid[y][x] = True  # Cell is born
                    # else: Cell stays dead
        
        self.grid = new_grid
        self.generation += 1
    
    def clear(self):
        """Clear the grid and reset generation counter."""
        self.grid = [[False for _ in range(self.width)] for _ in range(self.height)]
        self.generation = 0
    
    def load_pattern(self, pattern: List[Tuple[int, int]], offset_x: int = 0, offset_y: int = 0):
        """
        Load a pattern into the grid.
        
        Args:
            pattern: List of (x, y) coordinates representing live cells
            offset_x: X offset for placing the pattern
            offset_y: Y offset for placing the pattern
        """
        for x, y in pattern:
            self.set_cell(x + offset_x, y + offset_y, True)
    
    def get_living_cells(self) -> Set[Tuple[int, int]]:
        """
        Get coordinates of all living cells.
        
        Returns:
            Set of (x, y) coordinates of living cells
        """
        living_cells = set()
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x]:
                    living_cells.add((x, y))
        return living_cells
    
    def copy(self):
        """Create a deep copy of the current game state."""
        new_game = GameOfLife(self.width, self.height)
        new_game.grid = copy.deepcopy(self.grid)
        new_game.generation = self.generation
        return new_game
    
    def __str__(self) -> str:
        """String representation of the grid."""
        lines = [f"Generation: {self.generation}"]
        for row in self.grid:
            line = ""
            for cell in row:
                line += "██" if cell else "  "
            lines.append(line)
        return "\n".join(lines)
