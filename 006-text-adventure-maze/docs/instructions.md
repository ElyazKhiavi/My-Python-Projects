## Text Adventure Maze – Detailed Specification

### Project Overview
Build a small escape-room game played in the terminal. The player moves between rooms, picks up items, and must find the `"old key"` and use it in the exit room to win.

**Scope:** Use only dictionaries, lists, functions, loops, conditionals, string methods. No OOP, no external libraries.

---

### Data Model (provided below)

```python
rooms = {
    "hall": {
        "description": "You are in the Hall. A dusty chandelier hangs overhead.",
        "exits": {"north": "library", "east": "kitchen"},
        "item": None
    },
    "library": {
        "description": "You are in the Library. Shelves of ancient books line the walls.",
        "exits": {"south": "hall", "east": "exit"},
        "item": "old key"
    },
    "kitchen": {
        "description": "You are in the Kitchen. A cold stove and empty pots.",
        "exits": {"west": "hall", "north": "exit"},
        "item": None
    },
    "exit": {
        "description": "You are in the Exit Room. A massive locked door looms before you.",
        "exits": {"west": "kitchen", "south": "library"},
        "item": None
    }
}
```

**Player state:**
- `inventory = []` – list of item strings.
- `current_room = "hall"` – starting room name.

---

### Game Flow

1. Print a welcome message and instructions.
2. Repeat until the player wins or types `quit`:
   - Show current room description, exits, and any item lying there.
   - Ask for a command.
   - Execute the command.
3. If the player types `use` while in the `"exit"` room and has `"old key"` in inventory, they win and the game ends.

---

### Commands

| Command | Action |
|---------|--------|
| `go <direction>` | Move in one of the directions listed in the room’s `exits` (e.g., `go north`). If invalid, print `"You can't go that way."` and stay in the room. |
| `take` | If the current room has an `item` (not `None`), add it to inventory, set the room’s item to `None`, and print `"You picked up old key."` (or item name). If no item, print `"There is nothing to take."` |
| `use` | If current room is `"exit"` and `"old key"` in inventory, print a win message and end. If in exit without key, print `"You need the old key to unlock the door."` If elsewhere, print `"There is nothing to use here."` |
| `help` | Reprint the command list. |
| `inventory` | (optional) Print the contents of inventory. |
| `quit` | Exit the game immediately. |

---

### Required Functions

Implement at least these functions. You may add others if helpful.

```python
def show_room(room):
    """Print room description, available exits, and any item present."""
    pass

def move(direction, current_room):
    """
    Attempt to move in the given direction.
    Returns the new room name if valid, otherwise returns current_room.
    Prints an error message if the move is invalid.
    """
    pass

def take_item(current_room, inventory):
    """
    If the current room has an item, add it to inventory,
    remove it from the room, and print a confirmation.
    Otherwise print that there is nothing to take.
    """
    pass

def use_item(current_room, inventory):
    """
    If current_room == "exit" and "old key" in inventory, return True (win).
    Otherwise print an appropriate message and return False.
    """
    pass
```

**Note:** The `move` function should look up `rooms[current_room]["exits"][direction]`. If the direction isn’t a key, it’s invalid.

---

### Edge Cases to Handle

- **Invalid direction** – e.g., `go up` or `go north` when no north exit. Don’t crash.
- **Taking an item twice** – after first take, the room’s item becomes `None`. Second take should say nothing to take.
- **Using the key before reaching the exit** – print something sensible, don’t end game.
- **Using in exit without key** – print a hint, don’t end game.
- **Input case/whitespace** – convert to lowercase and strip; treat `"Go North"` and `"go north"` the same.
- **Unknown command** – print `"Invalid command. Type 'help'."`

---

### Sample Output

```
Welcome to the Text Adventure Maze!
Find the old key and use it in the exit room to escape.
Type 'help' for commands.

You are in the Hall. A dusty chandelier hangs overhead.
Exits: north, east
Items: none

> go north

You are in the Library. Shelves of ancient books line the walls.
Exits: south, east
Items: old key

> take
You picked up old key.

> go south

You are in the Hall. A dusty chandelier hangs overhead.
Exits: north, east
Items: none

> go east

You are in the Kitchen. A cold stove and empty pots.
Exits: west, north
Items: none

> go north

You are in the Exit Room. A massive locked door looms before you.
Exits: west, south
Items: none

> use
You unlocked the exit! You escaped! 🎉
```

---

### Tips

- Use `command.split()` to parse two-word commands:  
  ```python
  if command.startswith("go "):
      direction = command[3:]  # e.g., "north"
  ```
  Or use `split(" ", 1)`.
- When printing exits, `", ".join(rooms[current_room]["exits"].keys())` is useful.
- Keep the main loop clean: one big `while True`, call functions, then check win condition.
- Test each command path before adding the next.
- Don't modify `rooms` except in `take_item`.