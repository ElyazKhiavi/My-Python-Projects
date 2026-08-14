# Project 2: Text Adventure Maze

Create a short escape‑room game using a dictionary of rooms, functions, and a player inventory list.  
The player moves between rooms, picks up items, and must find the key to unlock the exit.

## Requirements

- `rooms` dict: each room name maps to another dict with `"description"`, `"exits"` (directions → room), `"item"` (or `None`).
- Player starts in `"hall"` with empty inventory.
- Functions:
  - `show_room(room)` – print description, exits, item if present.
  - `move(direction, current_room)` – returns new room or `None` if invalid.
  - `take_item(current_room, inventory)` – adds item to inventory, removes from room.
  - `use_item(inventory)` – checks if key is in inventory, wins game if used in exit room.
- Main loop:
  - Show current room.
  - Accept commands: `go <direction>`, `take`, `use`, `help`, `quit`.
  - If `use` and inventory has `"key"` and current room is `"exit"`, print win and end.
  - Otherwise continue until win or `quit`.

## Sample Output

```
You are in the Hall.
Exits: north, east
Items: none

> go north
You are in the Library.
Exits: south, east
Items: old key

> take
You picked up old key.

> go south
You are in the Hall.
Exits: north, east
Items: none

> go east
You are in the Exit Room.
Exits: west
Items: none

> use
You unlocked the exit! You escaped! 🎉
```

---
