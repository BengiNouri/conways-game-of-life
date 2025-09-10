#!/usr/bin/env python3
"""
Conway's Game of Life - Main Entry Point

Run this script to start the interactive Conway's Game of Life simulation.
"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from interface import main

if __name__ == "__main__":
    main()
