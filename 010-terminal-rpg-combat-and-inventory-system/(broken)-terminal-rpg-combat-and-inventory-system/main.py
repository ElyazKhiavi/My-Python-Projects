import random
from items import Item
from characters import Player, Enemy

ENEMY_INITIAL_STATS = [
    {"name": "Goblin", "max_hp": 50, "attack_power": 10},
    {"name": "Orc", "max_hp": 80, "attack_power": 15},
    # add more enemy types
]
INITIAL_ITEMS = {
    "health_potion": {
        "name": "Health Potion",
        "description": "Restores 30 HP",
        "effect_type": "hp",
        "value": 30,
        "turns": 1,
        "quantity": 2,
    },
    "mana_potion": {
        "name": "Mana Potion",
        "description": "Restores 20 HP",
        "effect_type": "ad",
        "value": 20,
        "turns": 1,
        "quantity": 1,
    },
    "berserk_potion": {
        "name": "Berserk Elixir",
        "description": "+10 Attack for 3 turns",
        "effect_type": "ad",
        "value": 10,
        "turns": 3,
        "quantity": 1,
    },
}


def print_message(message, round=None):
    print()
    print("=" * 30)
    if message == "round":
        print(f"=== RPG ARENA - Round {round} ===")
    elif message == "victory":
        print("🏆 VICTORY! You cleared the arena. 🏆")
    elif message == "defeat":
        print("💀 DEFEAT! You have fallen in battle. 💀")
    elif message == "chicken":
        print("🐔 You Fled the arena! You are a chicken! 🐔")

    print("=" * 30)


# ==========================Player Related ==========================================
def fill_player_inventory(player):
    inventory = player.inventory
    if INITIAL_ITEMS:
        for key, value in INITIAL_ITEMS.items():
            new_item = Item(
                name=value["name"],
                description=value["description"],
                effect_type=value["effect_type"],
                value=value["value"],
                turns=value["turns"],
            )
            inventory.add_item(key, new_item, value["quantity"])
    else:
        return None


def actions():
    print("\nActions:")
    print("1. Attack")
    print("2. Use Item")
    print("3. Flee")
    while True:
        ans = input("Choose an action: ").strip()
        if ans not in ["1", "2", "3"]:
            print("Please enter in a 1,2 or 3.")
            continue
        return ans


def choose_target(enemies):
    print("Which enemy to attack?")
    enemy = None
    for enemy in enemies:
        print(f"{enemy}. {enemies[enemy].name}")
    while True:
        ans = input("Choose target: ")
        if ans in enemies:
            return ans
        print("Please choose a valid target.")


def choose_item(player, enemies):
    inventory = player.inventory

    last_index_number = 0
    items_dict = {}
    if inventory.items:
        for i, item in enumerate(inventory.items, start=1):
            items_dict[f"{i}"] = item
            last_index_number += 1
    else:  # inventory empty
        return players_turn(player, enemies)

    # Print items
    inventory.list_items()
    print(f"{last_index_number+1}. Back")

    while True:
        ans = input("Choose item to use: ")
        if ans in items_dict:
            item = items_dict[ans]
            print(f"You drink the {inventory.items[item].name}!")
        elif ans == f"{last_index_number+1}":
            return players_turn(player, enemies)
        else:
            print("Invalid choice!")
            continue


def players_turn(player, enemies):
    action = actions()
    if action == "1":
        target = choose_target(enemies)
        strick_message, enemy_hp = player.attack(enemies[target])
        print(strick_message)
        print(enemy_hp)
        # remove enemy if they died
        if not enemies[target].is_alive():
            print(f"{enemies[target].name} has been defeated!")
            enemies.pop(target)
        return "attack"
    elif action == "2":
        choose_item(player, enemies)
        return "choose_item"
    elif action == "3":
        # Flee!?
        return "fled"


# =======================Enemy Related =============================


def create_enemies(number_of_enemies):
    enemies = {}
    for i in range(number_of_enemies):
        enemy_stats = random.choice(ENEMY_INITIAL_STATS)
        enemy = Enemy(
            enemy_stats["name"], enemy_stats["max_hp"], enemy_stats["attack_power"]
        )
        enemies[f"{i+1}"] = enemy
    return enemies


def show_enemies(enemies):
    print("👹 Enemies:")
    for enemy in enemies:
        print(
            f"{enemy}. {enemies[enemy].name} (HP: {enemies[enemy].current_hp}/{enemies[enemy].max_hp})"
        )


def enemies_turn(player, enemies):
    print("\n--- Enemy Turn ---")
    for enemy in enemies:
        # reset all enemy defense if they still have it
        enemies[enemy].is_defending = False
        print(enemies[enemy].decide_action(player))


def main():
    player = Player("Warrior")
    fill_player_inventory(player)
    enemies = create_enemies(2)

    game_over = False
    round = 1
    while not game_over:
        print_message("round", round)
        # show enemies
        show_enemies(enemies)
        # show player
        print(f"\n⚜️ {player}")
        print(f"Active Buffs: None")

        p_turn = players_turn(player, enemies)
        if p_turn == "flee":
            print_message("chicken")
            break
        enemies_turn(player, enemies)

        # check victory
        if not enemies:
            print("All enemies have been defeated!")
            print_message("victory")
            game_over = True
            break
        # check defeat
        if not player.is_alive():
            print("You have 0 HP left.")
            print_message("defeat")
            game_over = True
            break


if __name__ == "__main__":
    main()
