#!/usr/bin/env python3
"""
Simplified Interactive Conway's Game of Life
Works better in PowerShell with menu-driven interface
"""

import sys
import os
import time

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game_of_life import GameOfLife
from patterns import PATTERNS

class SimpleGameInterface:
    def __init__(self, width=40, height=20):
        self.game = GameOfLife(width, height)
        self.running = True
        
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        
    def display_game(self):
        self.clear_screen()
        print("🎮 Conway's Game of Life - Interactive Mode")
        print("=" * 50)
        print(f"Generation: {self.game.generation}")
        print("-" * (self.game.width * 2 + 4))
        
        # Display grid
        for y in range(self.game.height):
            line = "│ "
            for x in range(self.game.width):
                line += "██" if self.game.get_cell(x, y) else "  "
            line += " │"
            print(line)
            
        print("-" * (self.game.width * 2 + 4))
        
    def show_menu(self):
        print("\n📋 MENU OPTIONS:")
        print("1. Load a pattern")
        print("2. Run simulation (auto-advance)")
        print("3. Next generation (single step)")
        print("4. Clear grid")
        print("5. Create custom pattern")
        print("6. Run famous pattern showcase")
        print("0. Quit")
        print("-" * 30)
        
    def get_user_choice(self):
        try:
            choice = input("Enter your choice (0-6): ").strip()
            return choice
        except (KeyboardInterrupt, EOFError):
            return "0"
            
    def load_pattern_menu(self):
        self.clear_screen()
        print("🔤 SELECT A PATTERN:")
        print("=" * 40)
        
        pattern_list = list(PATTERNS.keys())
        categories = {
            "Still Lifes": ["block", "beehive", "loaf", "boat", "tub"],
            "Oscillators": ["blinker", "toad", "beacon", "pulsar", "pentadecathlon"],
            "Spaceships": ["glider", "lightweight_spaceship", "middleweight_spaceship", "heavyweight_spaceship"],
            "Methuselahs": ["r_pentomino", "diehard", "acorn"],
            "Guns": ["gosper_glider_gun", "glider_gun_small"]
        }
        
        choice_map = {}
        counter = 1
        
        for category, patterns in categories.items():
            print(f"\n🎯 {category}:")
            for pattern in patterns:
                if pattern in PATTERNS:
                    print(f"  {counter}. {pattern.replace('_', ' ').title()}")
                    choice_map[str(counter)] = pattern
                    counter += 1
        
        print("\n0. Back to main menu")
        print("-" * 40)
        
        try:
            choice = input("Enter pattern number: ").strip()
            if choice == "0":
                return None
            elif choice in choice_map:
                return choice_map[choice]
            else:
                print("Invalid choice!")
                time.sleep(1)
                return None
        except (KeyboardInterrupt, EOFError):
            return None
            
    def place_pattern(self, pattern_name):
        pattern = PATTERNS[pattern_name]
        
        # Center the pattern
        center_x = self.game.width // 2
        center_y = self.game.height // 2
        
        # Clear the grid first
        self.game.clear()
        
        # Load pattern at center
        self.game.load_pattern(pattern, center_x - 5, center_y - 3)
        
        print(f"✅ Loaded {pattern_name.replace('_', ' ').title()}!")
        time.sleep(1)
        
    def run_simulation(self):
        self.clear_screen()
        print("🚀 Running simulation... Press Ctrl+C to stop")
        print("-" * 40)
        
        try:
            generation_count = 0
            while generation_count < 100:  # Limit to prevent infinite running
                self.display_game()
                print(f"\n⏳ Auto-running... Generation {generation_count + 1}")
                print("Press Ctrl+C to stop")
                
                time.sleep(0.5)  # Adjust speed here
                self.game.next_generation()
                generation_count += 1
                
        except KeyboardInterrupt:
            print("\n⏸️ Simulation stopped by user")
            
        input("\nPress Enter to return to menu...")
        
    def create_custom_pattern(self):
        self.clear_screen()
        print("🎨 CREATE CUSTOM PATTERN")
        print("=" * 30)
        print("Enter coordinates (x,y) for living cells.")
        print("Example: 10,5 means position x=10, y=5")
        print("Enter 'done' when finished, 'clear' to start over")
        print(f"Grid size: {self.game.width} x {self.game.height}")
        print("-" * 30)
        
        self.game.clear()
        
        while True:
            try:
                coord_input = input("Enter coordinate (x,y) or 'done'/'clear': ").strip().lower()
                
                if coord_input == 'done':
                    break
                elif coord_input == 'clear':
                    self.game.clear()
                    print("Grid cleared!")
                    continue
                    
                # Parse coordinates
                if ',' in coord_input:
                    parts = coord_input.split(',')
                    if len(parts) == 2:
                        try:
                            x = int(parts[0].strip())
                            y = int(parts[1].strip())
                            
                            if 0 <= x < self.game.width and 0 <= y < self.game.height:
                                self.game.set_cell(x, y, True)
                                print(f"✅ Cell at ({x},{y}) set to alive")
                            else:
                                print(f"❌ Coordinates out of bounds! Use 0-{self.game.width-1}, 0-{self.game.height-1}")
                        except ValueError:
                            print("❌ Invalid number format!")
                    else:
                        print("❌ Use format: x,y")
                else:
                    print("❌ Use format: x,y")
                    
            except (KeyboardInterrupt, EOFError):
                break
                
        print("Custom pattern created!")
        time.sleep(1)
        
    def showcase_patterns(self):
        showcase = [
            ("glider", "The classic glider - moves diagonally"),
            ("blinker", "Simple oscillator - flips every generation"),
            ("pulsar", "Beautiful period-3 oscillator"),
            ("r_pentomino", "Methuselah - evolves for 1,103 generations!"),
            ("gosper_glider_gun", "The famous glider gun!")
        ]
        
        for pattern_name, description in showcase:
            self.clear_screen()
            print(f"🌟 SHOWCASE: {pattern_name.replace('_', ' ').title()}")
            print(f"📝 {description}")
            print("=" * 60)
            
            # Load pattern
            self.game.clear()
            pattern = PATTERNS[pattern_name]
            center_x = self.game.width // 2
            center_y = self.game.height // 2
            self.game.load_pattern(pattern, center_x - 5, center_y - 3)
            
            # Show evolution
            for gen in range(15):
                self.display_game()
                print(f"\n👀 Watching evolution... Generation {gen}")
                print("(This is just a preview - use menu option 2 for full simulation)")
                time.sleep(0.6)
                self.game.next_generation()
                
            input(f"\n✨ {pattern_name.replace('_', ' ').title()} showcase complete! Press Enter for next...")
            
    def run(self):
        # Load a simple pattern to start
        self.game.load_pattern(PATTERNS["glider"], 10, 8)
        
        while self.running:
            self.display_game()
            self.show_menu()
            
            choice = self.get_user_choice()
            
            if choice == "0":
                self.running = False
                self.clear_screen()
                print("👋 Thanks for playing Conway's Game of Life!")
                
            elif choice == "1":
                pattern_name = self.load_pattern_menu()
                if pattern_name:
                    self.place_pattern(pattern_name)
                    
            elif choice == "2":
                self.run_simulation()
                
            elif choice == "3":
                self.game.next_generation()
                print("⏩ Advanced one generation!")
                time.sleep(0.5)
                
            elif choice == "4":
                self.game.clear()
                print("🧹 Grid cleared!")
                time.sleep(0.5)
                
            elif choice == "5":
                self.create_custom_pattern()
                
            elif choice == "6":
                self.showcase_patterns()
                
            else:
                print("❌ Invalid choice! Please try again.")
                time.sleep(1)

if __name__ == "__main__":
    print("🎮 Starting Conway's Game of Life...")
    print("Loading...")
    time.sleep(1)
    
    try:
        game = SimpleGameInterface()
        game.run()
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")
