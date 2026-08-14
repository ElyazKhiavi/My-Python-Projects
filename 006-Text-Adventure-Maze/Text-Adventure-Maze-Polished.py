# Text Adventure Maze
# --------------------
# A short escape-room game. The player moves between rooms,
# picks up items, and must find the key to unlock the exit.
# No OOP, no external libraries – only dictionaries, lists, functions.

import copy   # needed for deep copying the rooms dictionary
import os     # used for clearing the screen (platform-dependent)

# Constant for the key item name – makes the code easier to read and change later.
OLD_KEY = "old key"

# The original room definitions. This is the template – we will never modify it directly.
ROOMS = {
    "hall": {
        "description": "You are in the Hall. A dusty chandelier hangs overhead.",
        "exits": {"north": "library", "east": "kitchen"},
        "item": None,
    },
    "library": {
        "description": "You are in the Library. Shelves of ancient books line the walls.",
        "exits": {"south": "hall", "east": "exit"},
        "item": OLD_KEY,
    },
    "kitchen": {
        "description": "You are in the Kitchen. A cold stove and empty pots.",
        "exits": {"west": "hall", "north": "exit"},
        "item": None,
    },
    "exit": {
        "description": "You are in the Exit Room. A massive locked door looms before you.",
        "exits": {"west": "library", "south": "kitchen"},
        "item": None,
    },
}


def parse_command(command):
    """
    Split a user command into (command_word, is_movement).
    - If the command starts with 'go ', we treat the rest as a direction
      and return (direction, True).
    - Otherwise, we return the whole command and False.
    """
    if command.startswith("go "):
        return command[3:], True      # strip 'go ' and return direction
    else:
        return command, False         # not a movement command


def show_room(room_name, rooms):
    """
    Display the current room's description, available exits, and any item present.
    """
    room = rooms[room_name]
    print(f"\n{room['description']}")

    # Get a list of exit directions, join them with commas for clean output.
    exits = list(room["exits"].keys())
    exit_str = ", ".join(exits)
    print(f"Exits: {exit_str}")

    # Print item if present, otherwise 'none'.
    item = room["item"]
    print(f"Items: {item if item else 'none'}")


def show_help():
    """Print the list of available commands."""
    print("\n" + "=" * 40)
    print("         🏰 COMMANDS MENU")
    print("=" * 40)
    print("")
    print("  go <direction>   - Move north/south/east/west")
    print("  take             - Pick up item in current room")
    print("  use              - Use item (e.g., unlock exit)")
    print("  help             - Show this menu")
    print("  inventory        - Check your inventory")
    print("  quit             - Exit the game")
    print("")
    print("=" * 40)


def show_inventory(inventory):
    """Print the player's inventory, or a message if empty."""
    print("\n" + "=" * 40)
    print("         🎒 INVENTORY")
    print("=" * 40)
    print("")
    if not inventory:
        print("Inventory is currently empty!")
    else:
        for item in inventory:
            print(f"- {item}")
    print("")
    print("=" * 40)


def move(direction, current_room, rooms):
    """
    Try to move in the given direction.
    Returns (new_room, success_flag).
    If the direction is invalid, returns (current_room, False)
    and prints an error message.
    """
    room = rooms[current_room]
    if direction not in room["exits"]:
        print("You can't go that way.")
        return current_room, False
    return room["exits"][direction], True


def take_item(current_room, inventory, rooms):
    """
    If there is an item in the current room, add it to inventory,
    remove it from the room, and return the updated inventory.
    Otherwise print a message and return the unchanged inventory.
    """
    item_in_room = rooms[current_room]["item"]
    if item_in_room:
        inventory.append(item_in_room)
        print(f"You picked up {item_in_room}.")
        rooms[current_room]["item"] = None   # remove from room
    else:
        print("There is nothing to take.")
    return inventory


def use_item(current_room, inventory):
    """
    Check if the player can escape from the exit room using the key.
    Returns True if the player wins, otherwise False.
    """
    if current_room == "exit" and OLD_KEY in inventory:
        print("You unlocked the exit! You escaped! 🎉")
        return True
    elif current_room == "exit":
        print("You need the old key to unlock the door.")
    elif OLD_KEY in inventory:
        print("There is nothing to use here.")
    else:
        print("You need the old key first!")
    return False


def run_game():
    """
    Start a fresh game. Creates a deep copy of ROOMS so that
    modifications (like taking the key) do not affect the original.
    """
    # Deep copy the room dictionary – this makes each game independent.
    rooms = copy.deepcopy(ROOMS)

    inventory = []
    current_room = "hall"

    # Clear screen (optional). Not cross-platform but fine for this project.
    os.system("clear")   # change to "cls" on Windows if needed

    print("Welcome to the Text Adventure Maze!")
    print("Find the 'old key' and use it in the exit room to escape.")
    print("Type 'help' for commands.")

    while True:
        show_room(current_room, rooms)

        command = input("\n> ").strip().lower()
        # Parse the command: if it's a movement, we get (direction, True)
        command, is_movement = parse_command(command)

        if is_movement:
            # The command variable now holds the direction.
            current_room, moved = move(command, current_room, rooms)
        else:
            # Non-movement command.
            if command == "take":
                inventory = take_item(current_room, inventory, rooms)
            elif command == "use":
                game_over = use_item(current_room, inventory)
                if game_over:
                    return   # exit the game after winning
            elif command == "help":
                show_help()
            elif command == "inventory":
                show_inventory(inventory)
            elif command == "quit":
                print("Goodbye!")
                return
            else:
                print("Invalid command. Type 'help' for a list of commands.")


def main():
    """Main entry point. Currently runs a single game."""
    run_game()


if __name__ == "__main__":
    main()