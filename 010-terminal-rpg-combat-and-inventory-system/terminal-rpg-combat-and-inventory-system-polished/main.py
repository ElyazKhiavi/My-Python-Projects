# main.py
# --------
# Main game loop and user interface.

import random
from items import Item
from characters import Player, Enemy

# Enemy templates
ENEMY_INITIAL_STATS = [
    {"name": "Goblin", "max_hp": 50, "attack_power": 10},
    {"name": "Orc", "max_hp": 80, "attack_power": 15},
]

# Starting items for the player
INITIAL_ITEMS = {
    "health_potion": {
        "name": "Health Potion",
        "description": "Restores 30 HP",
        "effect_type": "hp",
        "value": 30,
        "turns": 0,
        "quantity": 2,
    },
    "mana_potion": {
        "name": "Mana Potion",
        "description": "Restores 20 Mana",
        "effect_type": "mana",
        "value": 20,
        "turns": 0,
        "quantity": 1,
    },
    "berserk_potion": {
        "name": "Berserk Elixir",
        "description": "+10 Attack for 3 turns",
        "effect_type": "berserk",
        "value": 10,
        "turns": 3,
        "quantity": 1,
    },
}


def print_banner(message):
    """Print a decorative banner."""
    print("\n" + "=" * 30)
    print(message)
    print("=" * 30)


def fill_player_inventory(player):
    """Create items from INITIAL_ITEMS and add them to the player's inventory."""
    for key, data in INITIAL_ITEMS.items():
        item = Item(
            name=data["name"],
            description=data["description"],
            effect_type=data["effect_type"],
            value=data["value"],
            turns=data["turns"]
        )
        player.inventory.add_item(key, item, data["quantity"])


def show_enemies(enemies):
    """Print all alive enemies."""
    print("👹 Enemies:")
    for key, enemy in enemies.items():
        print(f"{key}. {enemy.name} (HP: {enemy.current_hp}/{enemy.max_hp})")


def show_player(player):
    """Print player info including active buffs."""
    print(f"\n⚜️ {player}")
    if player.status_effects:
        buffs = []
        for name, data in player.status_effects.items():
            buffs.append(f"{name.title()} ({data['turns']} turns left)")
        print("Active Buffs: " + ", ".join(buffs))
    else:
        print("Active Buffs: None")


def choose_target(enemies):
    """Ask player which enemy to attack. Returns the enemy key."""
    print("Which enemy to attack?")
    for key, enemy in enemies.items():
        print(f"{key}. {enemy.name}")
    while True:
        choice = input("Choose target: ").strip()
        if choice in enemies:
            return choice
        print("Invalid target. Please choose a valid number.")


def choose_item(player):
    """
    Let the player select an item from inventory.
    Returns True if an item was used (turn consumed), False if player chose back.
    """
    if player.inventory.is_empty():
        print("Your inventory is empty.")
        return False

    print("\n--- Inventory ---")
    for line in player.inventory.list_items():
        print(line)

    # Build mapping from display number -> item key
    item_keys = list(player.inventory.items.keys())
    for i, key in enumerate(item_keys, start=1):
        print(f"{i}. {key.replace('_', ' ').title()}")
    print(f"{len(item_keys)+1}. Back")

    while True:
        choice = input("Choose item to use: ").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(item_keys):
                item_key = item_keys[idx-1]
                result = player.use_item(item_key)
                if result:
                    print(result)
                    return True
            elif idx == len(item_keys) + 1:
                return False
        print("Invalid choice. Try again.")


def players_turn(player, enemies):
    """Handle player's action. Returns 'flee' if the player flees, else None."""
    while True:
        print("\nActions:")
        print("1. Attack")
        print("2. Use Item")
        print("3. Flee")
        action = input("Choose an action: ").strip()

        if action == "1":
            if not enemies:
                return None
            target_key = choose_target(enemies)
            message, hp_info = player.attack(enemies[target_key])
            print(message)
            print(hp_info)
            if not enemies[target_key].is_alive():
                print(f"{enemies[target_key].name} has been defeated!")
                enemies.pop(target_key)
            return None

        elif action == "2":
            used = choose_item(player)
            if used:
                return None
            # If not used, loop back to action menu
            continue

        elif action == "3":
            return "flee"

        else:
            print("Invalid choice. Enter 1, 2, or 3.")


def enemies_turn(player, enemies):
    """All alive enemies take their turns."""
    print("\n--- Enemy Turn ---")
    for enemy in enemies.values():
        print(enemy.decide_action(player))


def main():
    player = Player("Warrior")
    fill_player_inventory(player)
    enemies = {}
    for i in range(2):
        stats = random.choice(ENEMY_INITIAL_STATS)
        key = str(i+1)
        enemies[key] = Enemy(stats["name"], stats["max_hp"], stats["attack_power"])

    round_number = 1
    game_over = False

    while not game_over:
        print_banner(f"=== RPG ARENA - Round {round_number} ===")
        show_enemies(enemies)
        show_player(player)

        flee = players_turn(player, enemies)
        if flee == "flee":
            print_banner("🐔 You fled the arena! You are a chicken! 🐔")
            break

        # Check victory before enemy turn
        if not enemies:
            print_banner("🏆 VICTORY! You cleared the arena. 🏆")
            game_over = True
            break

        enemies_turn(player, enemies)

        # Check defeat
        if not player.is_alive():
            print_banner("💀 DEFEAT! You have fallen in battle. 💀")
            game_over = True
            break

        round_number += 1


if __name__ == "__main__":
    main()