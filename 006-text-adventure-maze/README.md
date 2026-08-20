# Text-Adventure-Maze

> ⏱️ **Time Spent Coding:** `1h 50m`

## Core Concepts

- **Nested Dictionaries**: Representing rooms, exits, and items as key-value pairs.
- **State Management**: Tracking `current_room` and `inventory` list across a game loop.
- **String Parsing**: Using `.startswith()` and string slicing to extract directions from commands (e.g., `go north` -> `north`).
- **Deep Copying**: Using `copy.deepcopy()` to instantiate a fresh game state without mutating the original template dictionary.

## Solved Problems & Bugs

1. **Shallow Copy Bug (Critical)**:
   - _Problem_: `ROOMS.copy()` only copies the outer dictionary. Inner dictionaries (the rooms) are still shared. Taking the key modified the original `ROOMS` template, breaking replays.
   - _Solution_: Used `copy.deepcopy(ROOMS)` inside `run_game()` to create a completely independent copy at the start of each game.
2. **Hardcoded Exit Display**:
   - _Problem_: `print(f"Exits: {exits[0]}, {exits[1]}")` assumed exactly two exits. Would crash or format weirdly with 1 or 3 exits.
   - _Solution_: Replaced with `", ".join(exits)` to dynamically handle any number of exits.
3. **Global State Modification**:
   - _Problem_: `the_rooms` was a global variable modified by functions.
   - _Solution_: Moved `rooms = copy.deepcopy(ROOMS)` inside `run_game()` and passed `rooms` as an argument to functions (`show_room`, `move`, `take_item`).
4. **Cross-Platform Clearing**:
   - _Problem_: `os.system("clear")` fails on Windows.
   - _Solution_: Noted the limitation. For a beginner project, it's acceptable, but future implementations would use a try/except or a library like `rich` for cross-platform support.

## Syntax & Examples

**Deep copying a nested dictionary:**

```python
import copy
rooms = copy.deepcopy(ROOMS)
```

**Parsing two-word commands:**

```python
if command.startswith("go "):
    direction = command[3:]
    return direction, True
```
