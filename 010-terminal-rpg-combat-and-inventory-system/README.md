# Terminal RPG Combat & Inventory System

> ⏱️ **Time Spent Coding:** `~6h`

## Core Concepts
- **OOP Inheritance**: Using a base `Character` class that `Player` and `Enemy` inherit from, sharing common attributes like `max_hp` and `take_damage()`.
- **Object Composition**: The `Player` class contains an `Inventory` object, which in turn manages `Item` objects. 
- **Status Effects & Buffs**: Implementing temporary buffs (like 'Berserk') using a dictionary to track remaining turns and attack bonuses, decrementing them each round.
- **AI Decision Making**: Using random rolls and HP thresholds to dictate enemy behavior (Attack, Defend, Heal).

## Solved Problems & Bugs
1. **Inventory Use Logic**:
   - *Problem*: `use_item` was a stub, and `choose_item` used recursion which caused stack buildup and confusing flow.
   - *Solution*: Implemented `apply_effect()` in `Item` to mutate the player. Replaced recursion in `choose_item` with a `while True` loop that returns `True` if a turn is consumed, and `False` if the player hits "Back".
2. **Mana Cap Typo**:
   - *Problem*: `increase_mana` set `self.current_mana = self.current_mana` by mistake, allowing infinite mana stacking.
   - *Solution*: Changed to `self.current_mana = self.max_mana` to properly cap the value.
3. **Enemy AI Probability Bug**:
   - *Problem*: The `if/elif` logic gave 50% attack, 30% heal, 20% defend instead of the intended 60/20/20.
   - *Solution*: Restructured the roll logic: `<= 6` attacks, `<= 8` heals (if HP < 50%), `else` defends.
4. **Defense Flag Reset**:
   - *Problem*: Defense was reset aggressively at the start of the enemy turn.
   - *Solution*: Moved the `is_defending = False` reset inside the `take_damage()` method, so the defense is consumed exactly when the character is hit.

## Syntax & Examples
**Applying and tracking temporary buffs:**
```python
def add_status_effect(self, effect_name, turns, bonus=0):
    self.status_effects[effect_name] = {"turns": turns, "bonus": bonus}

def decrement_status_effects(self):
    expired = []
    for name, data in self.status_effects.items():
        data["turns"] -= 1
        if data["turns"] <= 0:
            expired.append(name)
    for name in expired:
        del self.status_effects[name]
```
