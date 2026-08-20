# Text Adventure Maze

# Use only dictionaries, lists, functions, loops, conditionals, string methods. No OOP, no external libraries.
import os

OLD_KEY = "old key"
ROOMS = {
    "hall": {
        "description": "You are in the Hall. A dusty chandelier hangs overhead.",
        "exits": {"north": "library", "east": "kitchen"},
        "item": None,
    },
    "library": {
        "description": "You are in the Library. Shelves of ancient books line the walls.",
        "exits": {"south": "hall", "east": "exit"},
        "item": OLD_KEY,  # take the key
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
the_rooms = ROOMS.copy()


def parse_command(command):
    if command.startswith("go "):
        return command[3:], True
    else:
        return command, False


def show_room(room):
    """Print room description, available exits, and any item present."""
    location = the_rooms[room]
    print(f"\n{location['description']}")
    exits = list(location["exits"].keys())
    print(f"Exits: {exits[0]}, {exits[1]}")
    print(f"Items: {location['item']}")


def show_help():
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


def move(direction, current_room):
    """
    Attempt to move in the given direction.
    Returns the new room name if valid, otherwise returns current_room.
    Prints an error message if the move is invalid.
    """
    room = the_rooms[current_room]
    if direction not in room["exits"]:
        return current_room, False
    return room["exits"][direction], True


def take_item(current_room, inventory):
    """
    If the current room has an item, add it to inventory,
    remove it from the room, and print a confirmation.
    Otherwise print that there is nothing to take.
    """
    item_in_room = the_rooms[current_room]["item"]
    if item_in_room:
        inventory.append(item_in_room)
        print(f"You picked up {item_in_room}.")
        the_rooms[current_room]["item"] = None
    else:
        print("There is nothing to take.")
    return inventory


def use_item(current_room, inventory):
    """
    If current_room == "exit" and "old key" in inventory, return True (win).
    Otherwise print an appropriate message and return False.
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


os.system("clear")
print("Welcome to the Text Adventure Maze!")
print("Find the 'old key' and use it in the exit room to escape.")
print("Type 'help' for commands.")


def run_game():
    # Resets on new game, defined and modified inside the function
    inventory = []
    current_room = "hall"

    while True:
        show_room(current_room)
        command = input("\n> ").lower().strip()
        command, is_direction = parse_command(command)
        if is_direction:
            current_room, moved = move(direction=command, current_room=current_room)
            if not moved:
                print("\n ==> Invalid direction, Read the exists.")
        else:
            if command == "take":
                inventory = take_item(current_room, inventory)
            elif command == "use":
                game_over = use_item(current_room, inventory)
                if game_over:
                    return

            elif command == "help":
                show_help()
            elif command == "inventory":
                show_inventory(inventory)
            elif command == "quit":
                print("How did you get out?!?")
                return
            else:
                print("\n ==> Invalid command. Type 'help'.")


def main():
    run_game()


if __name__ == "__main__":
    main()
