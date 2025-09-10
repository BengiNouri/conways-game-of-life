# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Key Commands

### Running the Application
```bash
python main.py
```
Start the interactive Conway's Game of Life with terminal interface.

### Running Examples
```bash
python examples/basic_example.py
```
Run demonstration scripts showing glider patterns and basic pattern evolution.

### Running Tests
Currently no test framework is set up. To add tests:
```bash
# Install pytest first: pip install pytest
python -m pytest tests/
```

### Development Workflow
Since this is a pure Python project with no external dependencies:
- No build step required
- No package installation needed
- Python 3.6+ is the only requirement

## Architecture Overview

### Core Components

**`src/game_of_life.py` - Game Engine**
- `GameOfLife` class: Core cellular automaton implementation
- Handles grid state, neighbor counting, and Conway's rules
- Key methods: `next_generation()`, `set_cell()`, `get_cell()`, `load_pattern()`
- Uses 2D boolean array for grid representation

**`src/interface.py` - Terminal UI**
- `GameInterface` class: Interactive terminal interface with threading
- Two modes: Edit mode (cursor control) and View mode (watch simulation)
- Cross-platform input handling (Windows vs Unix/Linux/Mac)
- Real-time visualization with Unicode characters and emojis

**`src/patterns.py` - Pattern Library**
- Comprehensive collection of famous Conway's Game of Life patterns
- Categories: Still lifes, Oscillators, Spaceships, Methuselahs, Guns
- Pattern utility functions: sizing, centering, descriptions
- Patterns stored as lists of (x, y) coordinate tuples

**`main.py` - Entry Point**
- Simple entry point that starts the interactive interface
- Handles Python path setup for src/ directory imports

### Threading Architecture
The interface uses 3 separate threads:
1. **Main thread**: Display/rendering loop
2. **Input thread**: Keyboard input handling 
3. **Game thread**: Simulation advancement when running

### Pattern System
Patterns are defined as coordinate lists representing living cells:
```python
GLIDER = [(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)]
```
All patterns in `PATTERNS` dictionary are accessible by string keys.

## Project Structure Context

```
src/
├── game_of_life.py    # Core engine - modify for rule changes or optimizations
├── interface.py       # UI layer - modify for controls or display changes  
├── patterns.py        # Pattern library - add new patterns here
examples/
├── basic_example.py   # Non-interactive demos - extend for new examples
main.py               # Entry point - minimal, rarely needs changes
```

## Development Notes

### Adding New Patterns
Add to `PATTERNS` dict in `patterns.py`:
```python
NEW_PATTERN = [(x1, y1), (x2, y2), ...]  # Live cell coordinates
PATTERNS['pattern_name'] = NEW_PATTERN
```

### Game Rules Modification
Conway's rules are implemented in `GameOfLife.next_generation()`. The core logic:
- Underpopulation: < 2 neighbors → death
- Survival: 2-3 neighbors → survives  
- Overpopulation: > 3 neighbors → death
- Reproduction: exactly 3 neighbors → birth

### Interface Customization
Key controls defined in `GameInterface.process_key()`:
- Edit mode: Arrow keys, Space (toggle), P (patterns), C (clear), R (run), V (view mode)
- View mode: R (run), +/- (speed), N (next), E (edit mode)

### Cross-Platform Considerations
- Input handling differs between Windows (`msvcrt`) and Unix (`termios`, `select`)
- Screen clearing uses `cls` on Windows, `clear` on Unix
- All platform-specific code is contained in `interface.py`

### Performance Characteristics
- Grid size affects performance (O(width × height) per generation)
- Terminal refresh rate optimized for smooth visualization
- No external dependencies - uses only Python standard library
