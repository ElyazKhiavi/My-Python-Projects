# Recipe Book & Meal Planner
# ---------------------------
# This program lets the user view recipes, scale them by servings,
# and cook them if enough ingredients are available in the pantry.
# Data is stored in a separate module (recipes.py) as a nested dict.

import recipes

# Load the recipe dictionary
THE_RECIPES = recipes.recipes

# Pantry: available ingredients with quantities.
pantry = {
    # --- MASS (grams) ---
    "flour": 500,
    "vanilla": 20,
    "cocoa": 100,
    "butter": 300,
    "sugar": 500,
    "baking powder": 50,
    "salt": 25,
    "black pepper": 15,
    "baking soda": 20,
    "cornstarch": 40,
    "rice": 1000,
    "oatmeal": 300,
    # --- VOLUME (milliliters) ---
    "milk": 500,
    "vegetable oil": 200,
    "water": 1000,
    # --- COUNT (pieces/units) ---
    "bananas": 5,
    "eggs": 10,
    "apples": 4,
    "oranges": 6,
    "onions": 3,
    "potatoes": 5,
}

# Ingredient categories for correct unit display
MASS = [
    "flour", "vanilla", "cocoa", "butter", "sugar",
    "baking powder", "salt", "black pepper", "baking soda",
    "cornstarch", "rice", "oatmeal",
]
VOLUME = ["milk", "vegetable oil", "water"]
COUNT = ["bananas", "eggs", "apples", "oranges", "onions", "potatoes"]


def check_type(ingredient):
    """
    Return the correct unit abbreviation for an ingredient.
    Mass → ' g', Volume → ' ml', Count → '' (no unit).
    """
    if ingredient in MASS:
        return " g"
    elif ingredient in VOLUME:
        return " ml"
    else:
        return ""


def show_pantry():
    """Print all items currently available in the pantry."""
    print("\n--- Pantry Item List ---")
    for ingredient, quantity in pantry.items():
        print(f"- {ingredient}: {quantity}{check_type(ingredient)}")


def display_recipe_list():
    """
    Show the recipe menu and ask the user to choose.
    Returns the user's choice as a lower-cased, stripped string.
    """
    print("\n--- Recipe Book ---")
    for key, data in THE_RECIPES.items():
        print(f"{key}. {data['name']} {data['emoji']}")
    print("p. Show pantry")
    print("x. Quit")
    return input("Choose: ").strip().lower()


def display_recipe_details(recipe_key):
    """Print the name, emoji, servings, and ingredients of a recipe."""
    recipe = THE_RECIPES[recipe_key]
    print(f"\n{recipe['name']} {recipe['emoji']} (serves {recipe['servings']}):")
    display_ingredients(recipe["ingredients"])


def display_ingredients(ingredients):
    """Print a dictionary of ingredients with correct units."""
    for ingredient, amount in ingredients.items():
        print(f"- {ingredient}: {amount}{check_type(ingredient)}")


def scale_recipe(recipe_key, new_servings):
    """
    Return a new dictionary of ingredients scaled to the desired servings.
    If the servings are unchanged, return a copy of the original ingredients.
    """
    recipe = THE_RECIPES[recipe_key]
    base_servings = recipe["servings"]
    base_ingredients = recipe["ingredients"]

    # Return a copy, never the original, to avoid accidental modification.
    if new_servings == base_servings:
        return base_ingredients.copy()

    ratio = new_servings / base_servings
    scaled = {}
    for ingredient, amount in base_ingredients.items():
        scaled[ingredient] = round(amount * ratio, 2)
    return scaled


def check_pantry(recipe_key, scaled_ingredients):
    """
    Compare scaled ingredients to the pantry.
    Returns a tuple:
      (enough, missing_ingredient, amount_needed, amount_available)
    If enough is True, the other three values are None.
    """
    for ingredient, amount_needed in scaled_ingredients.items():
        # Guard against future recipes using ingredients not in the pantry
        if ingredient not in pantry:
            return False, ingredient, amount_needed, 0

        amount_available = pantry[ingredient]
        if amount_needed > amount_available:
            return False, ingredient, amount_needed, amount_available

    return True, None, None, None


def cook_recipe(recipe_key, scaled_ingredients):
    """
    Deduct the used ingredients from the pantry and print a success message.
    Assumes check_pantry() has already confirmed there is enough.
    """
    for ingredient, amount in scaled_ingredients.items():
        pantry[ingredient] = round(pantry[ingredient] - amount, 2)

    recipe = THE_RECIPES[recipe_key]
    print(f"Cooking successful! Enjoy your {recipe['name'].title()} {recipe['emoji']}.")


def start_cooking():
    """
    Run one interaction with the user:
    - Show the recipe list and get a choice.
    - Handle quit, pantry, and invalid recipes.
    - For a valid recipe: show details, ask for servings,
      scale, check pantry, and cook if possible.
    """
    # Main menu loop – keep asking until a valid recipe or quit is chosen
    while True:
        choice = display_recipe_list()

        if choice == "x":
            return "OFF"
        elif choice == "p":
            show_pantry()
            return "ON"   # go back to the main loop after showing pantry

        if choice not in THE_RECIPES:
            print("That recipe is not on the list. Please try again.")
            continue

        # Valid recipe chosen – show details and break out of menu loop
        display_recipe_details(choice)
        break

    # Ask for the number of servings
    while True:
        try:
            servings = int(input("\nHow many servings? "))
            if servings < 1:
                print("Servings must be at least 1.")
                continue
            break
        except ValueError:
            print("Please enter a whole number.")

    # Scale the recipe to the requested servings
    scaled_ingredients = scale_recipe(choice, servings)
    print("\nScaled ingredients:")
    display_ingredients(scaled_ingredients)

    # Check if the pantry has enough of every ingredient
    enough, missing_ingredient, amount_needed, amount_available = check_pantry(
        choice, scaled_ingredients
    )

    if enough:
        print("Pantry check: all available.")
        cook_recipe(choice, scaled_ingredients)
    else:
        unit = check_type(missing_ingredient)
        print("Checking pantry...")
        print(
            f"Missing: {missing_ingredient} "
            f"(need {amount_needed}{unit}, have {amount_available}{unit})"
        )

    return "ON"


def main():
    """Main program loop. State becomes 'OFF' when the user quits."""
    state = "ON"
    while state != "OFF":
        state = start_cooking()
    print("Goodbye!")


if __name__ == "__main__":
    main()