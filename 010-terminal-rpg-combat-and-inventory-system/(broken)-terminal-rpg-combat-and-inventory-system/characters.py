from inventory import Inventory
import random

PLAYER_MAX_HP = 100
PLAYER_MAX_MANA = 50
PLAYER_INITIAL_ATTACK_POWER = 15
RANDOM_ROLL_RANGE = 3

MONSTER_HEAL_AMOUNT = 15


class Character:
    def __init__(self, name, max_hp, attack_power):
        self.name = name
        self.max_hp = max_hp
        self.current_hp = self.max_hp
        self.attack_power = attack_power
        self.is_defending = False  # defending lasts only one round if the next round they are not attacked they lose it

    def take_damage(self, amount):
        if self.is_defending:
            # if defending take half damage
            amount = amount // 2
        self.current_hp -= amount
        if self.current_hp < 0:
            self.current_hp = 0
        return f"HP: {self.current_hp}/{self.max_hp}"

    def heal(self, amount):
        self.current_hp += amount
        if self.current_hp > self.max_hp:  # over heal is not allowed
            self.current_hp = self.max_hp

        return f"HP: {self.current_hp}/{self.max_hp}"

    def calculate_attack(self):
        return self.attack_power + random.randint(-RANDOM_ROLL_RANGE, RANDOM_ROLL_RANGE)

    def is_alive(self):
        return self.current_hp > 0


class Player(Character):
    def __init__(
        self,
        name,
        max_hp=PLAYER_MAX_HP,
        max_mana=PLAYER_MAX_MANA,
        attack_power=PLAYER_INITIAL_ATTACK_POWER,
    ):
        super().__init__(name, max_hp, attack_power)
        self.max_mana = max_mana
        self.current_mana = self.max_mana
        self.inventory = Inventory()
        self.status_effects = {}

    def use_item(self, item_name, target):
        pass
    
    def increase_mana(self, amount):
        self.current_mana += amount
        if self.current_mana > self.max_mana:  # over heal is not allowed
            self.current_mana = self.current_mana

        return f"MANA: {self.current_mana}/{self.current_mana}"
    
    def attack(self, target):
        """Calculate the Damage"""
        """if player has effect add to attack damage"""

        damage = self.calculate_attack()
        # target already takes half damage this is for display only
        show_damage = damage
        target.take_damage(damage)
        if target.is_defending:
            show_damage = show_damage // 2
        return (
            f"You strike {target.name} for {show_damage} damage!",
            f"{target.name} HP: {target.current_hp}/{target.max_hp}",
        )

    def __str__(self):
        return f"Player: {self.name} (HP: {self.current_hp}/{self.max_hp} | Mana: {self.current_mana}/{self.max_mana})"


class Enemy(Character):

    def __init__(self, name, max_hp, attack_power):
        super().__init__(name, max_hp, attack_power)

    def decide_action(self, player):
        """Contains the AI logic to choose attack, defend, or heal. ==> random"""
        """Enemy AI: Enemies act randomly. 60% chance to attack, 20% chance to defend (halves damage taken on the next player turn), 20% chance to heal themselves for a small amount (if below 50% HP, otherwise they attack)."""

        chance = random.randint(1, 10)
        hp_per = (self.current_hp / self.max_hp) * 100
        if 1 <= chance <= 8:
            if 6 < chance <= 8 and hp_per < 50:
                # heal
                # this makes it if the health is not below half it just attacks but if not there is a 20 percent chance that it will heal instead
                self.heal(MONSTER_HEAL_AMOUNT)
                return f"{self.name} has healed for {MONSTER_HEAL_AMOUNT}! {self.name} HP: {self.current_hp}/{self.max_hp}."
            # attack
            attack = self.calculate_attack()
            player.take_damage(attack)
            return f"{self.name} attacks you for {attack} damage! Player HP: {player.current_hp}/{player.max_hp}."
        else:
            # defend
            self.is_defending = True
            return f"{self.name} is defending! Damage taken next turn will be halved."
