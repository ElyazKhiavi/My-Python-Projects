# characters.py
# --------------
# Contains Character (base), Player, and Enemy classes.

import random
from inventory import Inventory

# Constants
PLAYER_MAX_HP = 100
PLAYER_MAX_MANA = 50
PLAYER_INITIAL_ATTACK_POWER = 15
RANDOM_ROLL_RANGE = 3
MONSTER_HEAL_AMOUNT = 15


class Character:
    """Base class for all fighters."""
    
    def __init__(self, name, max_hp, attack_power):
        self.name = name
        self.max_hp = max_hp
        self.current_hp = max_hp
        self.attack_power = attack_power
        self.is_defending = False

    def take_damage(self, amount):
        """
        Reduce HP by amount, halving it if defending.
        Resets defending flag after being hit.
        """
        if self.is_defending:
            amount = amount // 2
            self.is_defending = False   # defense used up
        
        self.current_hp -= amount
        if self.current_hp < 0:
            self.current_hp = 0

    def heal(self, amount):
        """Increase HP but cap at max_hp."""
        self.current_hp += amount
        if self.current_hp > self.max_hp:
            self.current_hp = self.max_hp

    def calculate_attack(self):
        """Return base attack + random roll."""
        return self.attack_power + random.randint(-RANDOM_ROLL_RANGE, RANDOM_ROLL_RANGE)

    def is_alive(self):
        return self.current_hp > 0


class Player(Character):
    """The human player."""
    
    def __init__(self, name, max_hp=PLAYER_MAX_HP, max_mana=PLAYER_MAX_MANA,
                 attack_power=PLAYER_INITIAL_ATTACK_POWER):
        super().__init__(name, max_hp, attack_power)
        self.max_mana = max_mana
        self.current_mana = max_mana
        self.inventory = Inventory()
        # status_effects: e.g. {"berserk": {"turns": 3, "bonus": 10}}
        self.status_effects = {}

    def increase_mana(self, amount):
        """Restore mana but cap at max_mana."""
        self.current_mana += amount
        if self.current_mana > self.max_mana:
            self.current_mana = self.max_mana

    def add_status_effect(self, effect_name, turns, bonus=0):
        """Add or refresh a status effect."""
        self.status_effects[effect_name] = {"turns": turns, "bonus": bonus}

    def get_attack_bonus(self):
        """Return the total attack bonus from active status effects."""
        bonus = 0
        for effect in self.status_effects.values():
            bonus += effect["bonus"]
        return bonus

    def decrement_status_effects(self):
        """Reduce remaining turns for all active status effects, removing expired ones."""
        expired = []
        for name, data in self.status_effects.items():
            data["turns"] -= 1
            if data["turns"] <= 0:
                expired.append(name)
        for name in expired:
            del self.status_effects[name]

    def use_item(self, item_name):
        """
        Use an item from inventory on the player.
        Returns a feedback string, or None if the item doesn't exist.
        """
        item = self.inventory.get_item(item_name)
        if item is None:
            return None
        
        item.apply_effect(self)
        self.inventory.remove_item(item_name)
        return f"You use {item.name}."

    def attack(self, target):
        """
        Attack an enemy. Returns (message, enemy_hp_string).
        Decrements status effects after attacking (if any).
        """
        base_damage = self.calculate_attack()
        bonus = self.get_attack_bonus()
        total_damage = base_damage + bonus
        
        target.take_damage(total_damage)
        
        # Build message (optional buff message)
        if bonus > 0:
            message = f"Your berserk rage fuels your strike! You hit {target.name} for {total_damage} damage!"
        else:
            message = f"You strike {target.name} for {total_damage} damage!"
        
        # Decrement status effect durations at end of player turn
        self.decrement_status_effects()
        
        return message, f"{target.name} HP: {target.current_hp}/{target.max_hp}"

    def __str__(self):
        return (f"Player: {self.name} "
                f"(HP: {self.current_hp}/{self.max_hp} | Mana: {self.current_mana}/{self.max_mana})")


class Enemy(Character):
    """A computer‑controlled enemy."""
    
    def __init__(self, name, max_hp, attack_power):
        super().__init__(name, max_hp, attack_power)

    def decide_action(self, player):
        """
        AI logic:
        - 60% chance to attack
        - 20% chance to defend
        - 20% chance to heal if HP < 50%, otherwise attack
        Returns a message describing the action.
        """
        roll = random.randint(1, 10)
        hp_percent = (self.current_hp / self.max_hp) * 100

        if roll <= 6:
            # Attack
            damage = self.calculate_attack()
            player.take_damage(damage)
            return f"{self.name} attacks you for {damage} damage! Player HP: {player.current_hp}/{player.max_hp}."
        elif roll <= 8:
            # Could heal if low HP, otherwise attack
            if hp_percent < 50:
                self.heal(MONSTER_HEAL_AMOUNT)
                return f"{self.name} heals for {MONSTER_HEAL_AMOUNT}! HP: {self.current_hp}/{self.max_hp}."
            else:
                damage = self.calculate_attack()
                player.take_damage(damage)
                return f"{self.name} attacks you for {damage} damage! Player HP: {player.current_hp}/{player.max_hp}."
        else:
            # Defend
            self.is_defending = True
            return f"{self.name} is defending! Damage taken next turn will be halved."