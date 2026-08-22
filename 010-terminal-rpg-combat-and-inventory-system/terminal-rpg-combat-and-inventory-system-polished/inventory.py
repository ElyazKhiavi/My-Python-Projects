# inventory.py
# -------------
# A simple inventory that stores items and their quantities.

class Inventory:
    def __init__(self):
        # Each key is an item name (string), value is a dict with
        # "item" (Item object) and "quantity" (int).
        self.items = {}

    def add_item(self, item_name, item, qty=1):
        """Add an item to the inventory, or increase quantity if it exists."""
        if item_name in self.items:
            self.items[item_name]["quantity"] += qty
        else:
            self.items[item_name] = {"item": item, "quantity": qty}

    def remove_item(self, item_name):
        """
        Decrease quantity by 1. If quantity becomes 0, remove the item.
        Returns True if removal was successful, False otherwise.
        """
        if item_name in self.items:
            self.items[item_name]["quantity"] -= 1
            if self.items[item_name]["quantity"] <= 0:
                self.items.pop(item_name)
            return True
        return False

    def get_item(self, item_name):
        """Return the Item object if it exists, else None."""
        entry = self.items.get(item_name)
        return entry["item"] if entry else None

    def list_items(self):
        """Return a list of strings for displaying the inventory."""
        lines = []
        if not self.items:
            lines.append("Inventory is empty.")
        else:
            for key, data in self.items.items():
                item = data["item"]
                qty = data["quantity"]
                lines.append(f"- {item.name} (x{qty}) - {item.description}")
        return lines

    def is_empty(self):
        return len(self.items) == 0