# Project 10: Terminal RPG Combat & Inventory System
**Difficulty:** 🟠 Challenging  
**Estimated Time:** 2h 30m – 3h  
**Concepts:** OOP (Inheritance & Composition), complex game loops, state management, dictionaries, lists, `random` module.

#### 📖 Detailed Description

You are building a turn-based RPG arena simulator. The player faces a wave of multiple enemies. The game proceeds in rounds: the player takes one action, then all alive enemies take their turns one by one.

**Combat Mechanics:**

- **Damage:** Base attack power + a random roll (e.g., `random.randint(-3, 3)`) to simulate dice rolls.
- **Items:** The player has a limited inventory. Using an item consumes their turn.
  - _Health Potion:_ Restores 30 HP (cannot exceed max HP).
  - _Mana Potion:_ Restores 20 Mana.
  - _Berserk Elixir:_ Grants a status effect that adds +10 damage to every attack for the next 3 turns.
- **Status Effects:** The player needs a way to track active buffs. A dictionary like `self.status_effects = {"berserk": 3}` works well. Decrement the turn count at the end of the player's turn.
- **Enemy AI:** Enemies act randomly. 60% chance to attack, 20% chance to defend (halves damage taken on the next player turn), 20% chance to heal themselves for a small amount (if below 50% HP, otherwise they attack).

#### 🏗️ Suggested Class Architecture

**1. `items.py`**

- **Class `Item`:**
  - `__init__(self, name, description, effect_type, value)`
  - `apply_effect(self, target)`: Logic to modify the target's HP, Mana, or Status.

**2. `characters.py`**

- **Class `Character` (Base Class):**
  - `__init__(self, name, max_hp, attack_power)`
  - Attributes: `current_hp`, `is_defending` (bool)
  - Methods: `take_damage(amount)`, `heal(amount)`, `is_alive()`
- **Class `Player(Character)`:**
  - `__init__(self, name)`: Starts with 100 Max HP, 50 Max Mana, 15 Attack.
  - Attributes: `current_mana`, `inventory` (Instance of `Inventory` class), `status_effects` (dict).
  - Methods: `use_item(item_name, target)`, `attack(target)`.
- **Class `Enemy(Character)`:**
  - `__init__(self, name, max_hp, attack_power)`
  - Methods: `decide_action(player)`: Contains the AI logic to choose attack, defend, or heal.

**3. `inventory.py`** (Optional: can be merged into `Player`)

- **Class `Inventory`:**
  - `__init__(self)`: `self.items = {}` (Key: item name, Value: `Item` object & quantity).
  - Methods: `add_item(item, qty)`, `remove_item(item_name)`, `list_items()`.

**4. `main.py`**

- Initializes the game objects (Player, 2-3 Enemies).
- The main `while True` game loop.
- Functions for printing the HUD, handling player input, and executing enemy turns.

---

#### 🖥️ Detailed Console Output Examples

**Example 1: The Start of the Game & HUD**

```text
=========================================
=== RPG ARENA - Round 1 ===
=========================================
Enemies:
1. Goblin (HP: 50/50)
2. Orc (HP: 80/80)

Player: Warrior (HP: 100/100 | Mana: 50/50)
Active Buffs: None

Actions:
1. Attack
2. Use Item
3. Flee
Choose an action: 1
```

**Example 2: Player Attacks and Enemy Turn**

```text
Choose an action: 1
Which enemy to attack?
1. Goblin
2. Orc
Choose target: 1

You strike Goblin for 16 damage!
Goblin HP: 34/50

--- Enemy Turn ---
Goblin attacks you for 12 damage! Player HP: 88/100.
Orc is defending! Damage taken next turn will be halved.
=========================================
=== RPG ARENA - Round 2 ===
=========================================
...
```

**Example 3: Player Uses Item (Berserk Elixir)**

```text
Choose an action: 2
--- Inventory ---
1. Health Potion (x2) - Restores 30 HP
2. Berserk Elixir (x1) - +10 Attack for 3 turns
3. Back

Choose item to use: 2
You drink the Berserk Elixir! Your attack power increased by 10 for 3 turns.
Active Buffs: Berserk (3 turns left)

--- Enemy Turn ---
Goblin attacks you for 10 damage! Player HP: 78/100.
Orc attacks you for 15 damage! Player HP: 63/100.
```

**Example 4: Player Attacks with Buff Active**

```text
Choose an action: 1
Which enemy to attack?
1. Goblin
2. Orc
Choose target: 1

Your Berserk rage fuels your strike! You hit Goblin for 26 damage!
Goblin HP: 8/50
(Berserk turns left: 2)

--- Enemy Turn ---
...
```

**Example 5: Victory / Defeat**

```text
You strike Goblin for 14 damage!
Goblin has been defeated!
All enemies have been defeated!
=========================================
🏆 VICTORY! You cleared the arena. 🏆
=========================================
```

```text
--- Enemy Turn ---
Orc uses Heavy Strike! He hits you for 25 damage.
You have 0 HP left.
=========================================
💀 DEFEAT! You have fallen in battle. 💀
=========================================
```

---

#### ✅ Acceptance Criteria (Checklist)

- [x] `Character` base class is used, and `Player`/`Enemy` inherit from it.
- [] `Player` contains an `Inventory` object (composition).
- [ ] Player can attack a specific enemy from a list of alive enemies.
- [ ] Player can use items from their inventory; using an item consumes one quantity and ends the player's turn.
- [ ] Berserk Elixir applies a status effect that modifies attack damage and decreases its turn counter every round.
- [ ] Enemy AI successfully randomizes between attacking, defending, and healing based on the suggested probabilities.
- [ ] Defending reduces incoming damage by 50% for one turn, then resets.
- [ ] Game loop cleanly breaks on Player Death (HP <= 0) or all Enemies Dead, printing the appropriate win/loss message.
- [ ] No File I/O or Turtle graphics used. Standard library only.
