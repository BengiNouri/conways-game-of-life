#!/usr/bin/env python3
"""
Custom Conway's Game of Life Demo
Create your own patterns and watch them evolve!
"""

import sys
import os
import time

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game_of_life import GameOfLife
from patterns import PATTERNS

def demo_gosper_gun():
    """Demonstrate the famous Gosper Glider Gun - generates gliders forever!"""
    print("🔫 Gosper Glider Gun Demo - Watch it generate gliders!")
    print("=" * 50)
    
    # Create a larger grid for the gun
    game = GameOfLife(60, 30)
    
    # Load the Gosper Glider Gun
    gun = PATTERNS['gosper_glider_gun']
    game.load_pattern(gun, 5, 10)
    
    # Run for many generations to see gliders being created
    for generation in range(50):
        print(f"\nGeneration {generation}:")
        print(game)
        print("-" * 120)
        
        time.sleep(0.3)  # Slower so you can see the action
        game.next_generation()
        
        # Clear screen periodically for better viewing
        if generation % 10 == 0 and generation > 0:
            input("Press Enter to continue...")

def create_custom_pattern():
    """Create a custom pattern and watch it evolve."""
    print("🎨 Custom Pattern Demo")
    print("=" * 30)
    
    game = GameOfLife(30, 20)
    
    # Create a custom pattern - let's make a cross shape
    custom_pattern = [
        (10, 8), (10, 9), (10, 10), (10, 11), (10, 12),  # Vertical line
        (8, 10), (9, 10), (11, 10), (12, 10)             # Horizontal line
    ]
    
    game.load_pattern(custom_pattern, 0, 0)
    
    print("Starting with a cross pattern...")
    
    for generation in range(15):
        print(f"\nGeneration {generation}:")
        print(game)
        time.sleep(0.8)
        game.next_generation()

def pattern_showcase():
    """Showcase interesting patterns one by one."""
    interesting_patterns = [
        ('r_pentomino', 'R-Pentomino: Evolves for 1,103 generations!'),
        ('acorn', 'Acorn: Takes 5,206 generations to stabilize!'),
        ('diehard', 'Diehard: Dies out after exactly 130 generations'),
        ('pulsar', 'Pulsar: A beautiful period-3 oscillator')
    ]
    
    for pattern_name, description in interesting_patterns:
        print(f"\n🌟 {description}")
        print("=" * 60)
        
        game = GameOfLife(40, 25)
        pattern = PATTERNS[pattern_name]
        game.load_pattern(pattern, 15, 10)
        
        # Show first 10 generations of each
        for gen in range(10):
            print(f"\nGeneration {gen}:")
            print(game)
            time.sleep(0.5)
            game.next_generation()
        
        input("\nPress Enter for next pattern...")

if __name__ == "__main__":
    print("🎮 Welcome to Conway's Game of Life Custom Demo!")
    print("\nChoose what you'd like to see:")
    print("1. Gosper Glider Gun (generates gliders forever!)")
    print("2. Custom cross pattern evolution") 
    print("3. Showcase of famous patterns")
    
    try:
        choice = input("\nEnter your choice (1, 2, or 3): ").strip()
        
        if choice == '1':
            demo_gosper_gun()
        elif choice == '2':
            create_custom_pattern()
        elif choice == '3':
            pattern_showcase()
        else:
            print("Invalid choice. Running custom pattern demo...")
            create_custom_pattern()
            
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user. Thanks for playing!")
    except Exception as e:
        print(f"Error: {e}")
