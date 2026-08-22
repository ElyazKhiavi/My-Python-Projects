# items.py
# ---------
# Defines the Item class. Items have an effect type:
#   'hp'    → heal HP
#   'mana'  → restore mana
#   'berserk' → temporary attack boost for X turns

class Item:
    """A usable item that can affect a player."""
    
    def __init__(self, name, description, effect_type, value, turns=0):
        self.name = name
        self.description = description
        self.effect_type = effect_type  # 'hp', 'mana', 'berserk'
        self.value = value              # amount to heal / restore / boost
        self.turns = turns              # duration for temporary effects
    
    def apply_effect(self, target):
        """
        Apply this item's effect to the target (usually a Player).
        - 'hp'       → heal
        - 'mana'     → restore mana
        - 'berserk'  → grant temporary attack bonus
        """
        if self.effect_type == 'hp':
            target.heal(self.value)
        elif self.effect_type == 'mana':
            target.increase_mana(self.value)
        elif self.effect_type == 'berserk':
            # Add a temporary attack bonus for self.turns turns
            target.add_status_effect('berserk', self.turns, self.value)
    
    def __str__(self):
        return f"{self.name} - {self.description}"