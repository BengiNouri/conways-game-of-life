"""
Terminal Interface for Conway's Game of Life

Provides an interactive terminal-based interface to play and visualize
Conway's Game of Life simulation.
"""

import os
import sys
import time
import threading
from typing import Optional
from game_of_life import GameOfLife
from patterns import PATTERNS


class GameInterface:
    """Interactive terminal interface for Conway's Game of Life."""
    
    def __init__(self, width: int = 50, height: int = 25):
        """
        Initialize the game interface.
        
        Args:
            width: Grid width
            height: Grid height
        """
        self.game = GameOfLife(width, height)
        self.running = False
        self.paused = True
        self.speed = 0.2  # seconds between generations
        self.cursor_x = width // 2
        self.cursor_y = height // 2
        self.edit_mode = True
    
    def clear_screen(self):
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_grid(self):
        """Display the current game grid with UI elements."""
        self.clear_screen()
        
        # Title and status
        print("🎮 Conway's Game of Life")
        print(f"Generation: {self.game.generation}")
        print(f"Status: {'⏸️  PAUSED' if self.paused else '▶️  RUNNING'} | "
              f"Speed: {self.speed:.1f}s | "
              f"Mode: {'✏️  EDIT' if self.edit_mode else '👀 VIEW'}")
        print("-" * (self.game.width * 2 + 4))
        
        # Grid with border
        for y in range(self.game.height):
            line = "│ "
            for x in range(self.game.width):
                if self.edit_mode and x == self.cursor_x and y == self.cursor_y:
                    # Show cursor in edit mode
                    if self.game.get_cell(x, y):
                        line += "🟩"  # Live cell with cursor
                    else:
                        line += "🔳"  # Dead cell with cursor
                else:
                    line += "██" if self.game.get_cell(x, y) else "  "
            line += " │"
            print(line)
        
        print("-" * (self.game.width * 2 + 4))
        
        # Controls help
        if self.edit_mode:
            print("📝 EDIT MODE:")
            print("  Arrow keys: Move cursor  |  Space: Toggle cell  |  P: Load pattern")
            print("  R: Run/Pause  |  C: Clear  |  V: View mode  |  Q: Quit")
        else:
            print("👀 VIEW MODE:")
            print("  R: Run/Pause  |  +/-: Speed  |  N: Next gen  |  E: Edit mode  |  Q: Quit")
    
    def handle_input(self):
        """Handle user input in a separate thread."""
        try:
            while self.running:
                if os.name == 'nt':  # Windows
                    import msvcrt
                    if msvcrt.kbhit():
                        key = msvcrt.getch()
                        if key == b'\xe0':  # Arrow key prefix on Windows
                            key = msvcrt.getch()
                            if key == b'H':  # Up
                                self.move_cursor(0, -1)
                            elif key == b'P':  # Down
                                self.move_cursor(0, 1)
                            elif key == b'K':  # Left
                                self.move_cursor(-1, 0)
                            elif key == b'M':  # Right
                                self.move_cursor(1, 0)
                        else:
                            self.process_key(key.decode('utf-8', errors='ignore').upper())
                else:  # Unix/Linux/Mac
                    import select
                    import tty
                    import termios
                    
                    if select.select([sys.stdin], [], [], 0.1)[0]:
                        old_settings = termios.tcgetattr(sys.stdin)
                        try:
                            tty.cbreak(sys.stdin.fileno())
                            key = sys.stdin.read(1)
                            if key == '\x1b':  # Escape sequence
                                key += sys.stdin.read(2)
                                if key == '\x1b[A':  # Up
                                    self.move_cursor(0, -1)
                                elif key == '\x1b[B':  # Down
                                    self.move_cursor(0, 1)
                                elif key == '\x1b[D':  # Left
                                    self.move_cursor(-1, 0)
                                elif key == '\x1b[C':  # Right
                                    self.move_cursor(1, 0)
                            else:
                                self.process_key(key.upper())
                        finally:
                            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
                
                time.sleep(0.05)  # Small delay to prevent excessive CPU usage
        except Exception:
            pass  # Handle any input errors gracefully
    
    def move_cursor(self, dx: int, dy: int):
        """Move the cursor in edit mode."""
        if self.edit_mode:
            self.cursor_x = max(0, min(self.game.width - 1, self.cursor_x + dx))
            self.cursor_y = max(0, min(self.game.height - 1, self.cursor_y + dy))
    
    def process_key(self, key: str):
        """Process keyboard input."""
        if key == 'Q':
            self.running = False
        elif key == 'R':
            self.paused = not self.paused
        elif key == 'C' and self.edit_mode:
            self.game.clear()
        elif key == ' ' and self.edit_mode:
            current = self.game.get_cell(self.cursor_x, self.cursor_y)
            self.game.set_cell(self.cursor_x, self.cursor_y, not current)
        elif key == 'E' and not self.edit_mode:
            self.edit_mode = True
        elif key == 'V' and self.edit_mode:
            self.edit_mode = False
        elif key == 'N' and not self.edit_mode:
            self.game.next_generation()
        elif key == '+' and not self.edit_mode:
            self.speed = max(0.05, self.speed - 0.05)
        elif key == '-' and not self.edit_mode:
            self.speed = min(2.0, self.speed + 0.05)
        elif key == 'P' and self.edit_mode:
            self.show_pattern_menu()
    
    def show_pattern_menu(self):
        """Show pattern selection menu."""
        self.clear_screen()
        print("🔤 Select a Pattern:")
        print("-" * 40)
        
        pattern_list = list(PATTERNS.keys())
        for i, name in enumerate(pattern_list, 1):
            print(f"{i}. {name.replace('_', ' ').title()}")
        
        print("-" * 40)
        print("Enter pattern number (or 0 to cancel): ", end="", flush=True)
        
        try:
            choice = input().strip()
            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(pattern_list):
                    pattern_name = pattern_list[idx]
                    pattern = PATTERNS[pattern_name]
                    self.game.load_pattern(pattern, self.cursor_x, self.cursor_y)
        except (ValueError, KeyboardInterrupt):
            pass  # Invalid input or user cancelled
    
    def game_loop(self):
        """Main game loop running in a separate thread."""
        while self.running:
            if not self.paused and not self.edit_mode:
                self.game.next_generation()
            time.sleep(self.speed)
    
    def run(self):
        """Start the interactive game interface."""
        self.running = True
        
        # Start input handler and game loop in separate threads
        input_thread = threading.Thread(target=self.handle_input, daemon=True)
        game_thread = threading.Thread(target=self.game_loop, daemon=True)
        
        input_thread.start()
        game_thread.start()
        
        try:
            # Main display loop
            while self.running:
                self.display_grid()
                time.sleep(0.1)  # Refresh rate
        except KeyboardInterrupt:
            self.running = False
        
        # Clean up
        self.clear_screen()
        print("👋 Thanks for playing Conway's Game of Life!")


def main():
    """Main entry point for the game."""
    try:
        # Get terminal size if possible
        try:
            import shutil
            term_cols, term_rows = shutil.get_terminal_size()
            width = min(60, term_cols // 2 - 2)
            height = min(30, term_rows - 10)
        except:
            width, height = 50, 25
        
        game_interface = GameInterface(width, height)
        
        # Load a simple pattern to start
        glider = [(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)]
        game_interface.game.load_pattern(glider, width // 4, height // 4)
        
        game_interface.run()
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
