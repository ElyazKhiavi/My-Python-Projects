# Inventory


class Inventory:
    def __init__(self):
        self.items = {}
        """ (Key: item name, Value: Item object & quantity)."""

    def add_item(self, item_name, item, qty):
        self.items[item_name] = {"item": item, "quantity": qty}
        return self.items[item_name]

    def remove_item(self, item_name):
        if self.items.get(item_name):
            self.items.pop(item_name)
            return item_name
        return None

    def list_items(self):
        print("--- Inventory ---")
        if self.items:
            for index, key in enumerate(self.items, start=1):
                item = self.items[key]["item"]
                print(
                    f"{index}. {item.name} (x{self.items[key]['quantity']}) - {item.description}"
                )
            return True
        else:
            print("Inventory is empty!")
            return None
