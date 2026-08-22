
class Item:
    """a class to create items and add them to inventory items carry special effects"""

    def __init__(self, name, description, effect_type, value, turns):
        self.name = name
        self.description = description
        self.effect_type = effect_type
        self.value = value

    def apply_effect(self, target):
        '''Logic to modify the target's HP, Mana, or Status.'''
        if self.effect_type == 'hp':
            target.heal(self.value)

            return 
        elif self.effect_type == 'ad':
            target.attack_power += self.values
# Write this!
            
        elif self.effect_type == 'mana':
            target.increase_mana(self.value)

    def __str__(self):
        return f'{self.name} - {self.description}'
