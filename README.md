# Conway's Game of Life

A Python implementation of Conway's Game of Life with an interactive terminal interface.

## About

Conway's Game of Life is a cellular automaton devised by mathematician John Horton Conway in 1970. It is a zero-player game, meaning that its evolution is determined by its initial state, requiring no further input. One interacts with the Game of Life by creating an initial configuration and observing how it evolves.

### Rules

The universe of the Game of Life is an infinite, two-dimensional orthogonal grid of square cells, each of which is in one of two possible states, live or dead. Every cell interacts with its eight neighbors, which are the cells that are horizontally, vertically, or diagonally adjacent. At each step in time, the following transitions occur:

1. **Underpopulation**: Any live cell with fewer than two live neighbors dies
2. **Survival**: Any live cell with two or three live neighbors lives on to the next generation
3. **Overpopulation**: Any live cell with more than three live neighbors dies
4. **Reproduction**: Any dead cell with exactly three live neighbors becomes a live cell

## Features

- **Interactive Terminal Interface**: Full-featured terminal UI with real-time visualization
- **Edit Mode**: Create and modify patterns with cursor controls
- **View Mode**: Watch simulations run automatically with adjustable speed
- **Pattern Library**: Includes 20+ classic Conway's Game of Life patterns:
  - **Still Lifes**: Block, Beehive, Loaf, Boat, Tub
  - **Oscillators**: Blinker, Toad, Beacon, Pulsar, Pentadecathlon
  - **Spaceships**: Glider, Lightweight/Middleweight/Heavyweight Spaceships
  - **Methuselahs**: R-pentomino, Diehard, Acorn
  - **Guns**: Gosper Glider Gun and variants
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Example Scripts**: Includes demonstration scripts for learning

## Installation

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd conways-game-of-life
   ```

2. **Requirements**:
   - Python 3.6 or higher
   - No additional dependencies required (uses only Python standard library)

## Usage

### Interactive Mode

Run the main interactive interface:

```bash
python main.py
```

#### Controls

**Edit Mode (default)**:
- **Arrow Keys**: Move cursor around the grid
- **Space**: Toggle cell at cursor position (alive/dead)
- **P**: Load a pattern from the built-in library
- **C**: Clear the entire grid
- **R**: Start/pause the simulation
- **V**: Switch to view mode
- **Q**: Quit the application

**View Mode**:
- **R**: Start/pause the simulation
- **N**: Advance one generation manually
- **+/-**: Increase/decrease simulation speed
- **E**: Switch to edit mode
- **Q**: Quit the application

### Example Scripts

Run the basic example to see patterns in action:

```bash
python examples/basic_example.py
```

This will show you:
1. A glider moving across the screen
2. Various pattern demonstrations

### Programmatic Usage

You can also use the Game of Life engine programmatically:

```python
from src.game_of_life import GameOfLife
from src.patterns import PATTERNS

# Create a 50x30 grid
game = GameOfLife(50, 30)

# Load a glider pattern at position (10, 10)
glider = PATTERNS['glider']
game.load_pattern(glider, 10, 10)

# Run the simulation
for generation in range(100):
    print(f"Generation {generation}")
    print(game)
    game.next_generation()
```

## Project Structure

```
conways-game-of-life/
│
├── src/                     # Source code
│   ├── game_of_life.py      # Core game logic and GameOfLife class
│   ├── interface.py         # Interactive terminal interface
│   └── patterns.py          # Pattern definitions and utilities
│
├── examples/                # Example scripts
│   └── basic_example.py     # Basic usage demonstrations
│
├── tests/                   # Unit tests (for future implementation)
│
├── main.py                  # Main entry point
├── README.md               # This file
└── .gitignore              # Git ignore file
```

## Pattern Library

The project includes a comprehensive library of famous Conway's Game of Life patterns:

### Still Lifes (Never change)
- **Block**: Simple 2×2 square
- **Beehive**: Hexagonal shape
- **Loaf**: Asymmetric still life
- **Boat**: Small boat-like shape
- **Tub**: Simple tub with hole in center

### Oscillators (Repeat in cycles)
- **Blinker**: Period 2, simplest oscillator
- **Toad**: Period 2, flips back and forth
- **Beacon**: Period 2, blinking corners
- **Pulsar**: Period 3, common large oscillator
- **Pentadecathlon**: Period 15, long oscillator

### Spaceships (Move across the grid)
- **Glider**: Smallest spaceship, moves diagonally
- **Lightweight Spaceship**: Period 4, moves horizontally
- **Middleweight Spaceship**: Larger horizontal spaceship
- **Heavyweight Spaceship**: Largest common spaceship

### Methuselahs (Small patterns that evolve for a long time)
- **R-pentomino**: Evolves for 1,103 generations
- **Diehard**: Dies out after exactly 130 generations
- **Acorn**: Takes 5,206 generations to stabilize

### Guns (Generate other patterns)
- **Gosper Glider Gun**: First discovered gun, period 30
- **Small Glider Gun**: Compact glider gun variant

## Examples and Tips

### Creating Your Own Patterns

In edit mode, use the cursor and spacebar to create custom patterns:

1. Press arrow keys to move the cursor
2. Press space to toggle cells alive/dead
3. Press 'R' to run your pattern
4. Press 'V' to switch to view mode and watch it evolve

### Interesting Patterns to Try

1. **Start with a Glider**: Simple and demonstrates movement
2. **Load the Pulsar**: Great example of an oscillator
3. **Try the R-pentomino**: Small pattern that evolves for a very long time
4. **Experiment with the Gosper Glider Gun**: Watch it generate gliders

### Performance Notes

- Larger grids will run slower
- Complex patterns with many living cells may affect performance
- The terminal refresh rate is optimized for smooth visualization

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## Mathematical Background

Conway's Game of Life is:
- **Turing complete**: Can simulate any computer program
- **Deterministic**: Given the same initial state, will always evolve the same way
- **Discrete**: Time moves in discrete steps, cells are either alive or dead
- **Local**: Each cell's next state depends only on its immediate neighbors

## License

This project is open source and available under the MIT License.

## Acknowledgments

- John Horton Conway for creating the Game of Life
- The mathematical and computer science community for discovering and cataloging patterns
- All contributors to Conway's Game of Life research and implementations

## Further Reading

- [Conway's Game of Life - Wikipedia](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life)
- [LifeWiki](https://conwaylife.com/wiki/Main_Page) - Comprehensive pattern database
- [The Recursive Universe](https://www.amazon.com/Recursive-Universe-Cosmic-Complexity-Limits/dp/0198547358) by William Poundstone

---

🎮 **Happy exploring the Game of Life!** 🎮
