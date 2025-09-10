#!/usr/bin/env python3
"""
Basic Conway's Game of Life Example

This example demonstrates how to create a simple Game of Life simulation,
load a pattern, and run it for a few generations.
"""

import sys
import os
import time

# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from game_of_life import GameOfLife
from patterns import PATTERNS


def run_basic_example():
    """Run a basic Conway's Game of Life example."""
    
    # Create a 20x15 game grid
    game = GameOfLife(20, 15)
    
    # Load the classic glider pattern
    glider = PATTERNS['glider']
    game.load_pattern(glider, 2, 2)  # Place it at position (2, 2)
    
    print("🎮 Basic Conway's Game of Life Example")
    print("=====================================")
    print("Starting with a glider pattern...")
    print()
    
    # Run the simulation for 10 generations
    for generation in range(10):
        print(f"Generation {generation}:")
        print(game)
        print()
        
        # Wait a moment before next generation
        time.sleep(1)
        
        # Advance to next generation
        game.next_generation()
    
    print("Example complete! The glider has moved across the grid.")


def demonstrate_patterns():
    """Demonstrate several different patterns."""
    
    patterns_to_show = ['blinker', 'toad', 'beacon', 'block', 'beehive']
    
    print("🔤 Pattern Demonstration")
    print("=======================")
    
    for pattern_name in patterns_to_show:
        print(f"\\nPattern: {pattern_name.title()}")
        print("-" * 30)
        
        # Create a small grid for each pattern
        game = GameOfLife(15, 10)
        
        # Load pattern centered in the grid
        pattern = PATTERNS[pattern_name]
        game.load_pattern(pattern, 6, 4)  # Roughly center it
        
        # Show the pattern and its evolution
        for gen in range(3):
            print(f"Generation {gen}:")
            print(game)
            print()
            time.sleep(0.5)
            game.next_generation()


if __name__ == "__main__":
    print("Choose an example:")
    print("1. Basic glider example")
    print("2. Pattern demonstration")
    
    try:
        choice = input("Enter your choice (1 or 2): ").strip()
        
        if choice == '1':
            run_basic_example()
        elif choice == '2':
            demonstrate_patterns()
        else:
            print("Invalid choice. Running basic example...")
            run_basic_example()
            
    except KeyboardInterrupt:
        print("\\n\\nExample interrupted by user.")
    except Exception as e:
        print(f"Error running example: {e}")
