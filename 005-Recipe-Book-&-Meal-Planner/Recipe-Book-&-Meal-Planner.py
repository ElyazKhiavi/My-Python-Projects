# Recipe Book & Meal Planner
import recipes

# TODO 1: Create the recipes dict with indexing name servings ingredients and emoji

THE_RECIPES = recipes.recipes

# TODO 2: Create pantry for the available quantity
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

# --- Sorted Lists ---
MASS = [
    "flour",
    "vanilla",
    "cocoa",
    "butter",
    "sugar",
    "baking powder",
    "salt",
    "black pepper",
    "baking soda",
    "cornstarch",
    "rice",
    "oatmeal",
]

VOLUME = ["milk", "vegetable oil", "water"]

COUNT = ["bananas", "eggs", "apples", "oranges", "onions", "potatoes"]

# TODO 3: Create menu that shows all the recipes and quit

def show_pantry():
    print("\n--- Pantry Item List ---")
    for ingredient,quantity in pantry.items():
        print(f"- {ingredient}: {quantity}{check_type(ingredient)}")

def show_recipes(name=False):
    if name:
        recipe = THE_RECIPES[name]
        print(f"\n{recipe['name']} {recipe['emoji']} (serves {recipe['servings']}):")
        show_ingredients(recipe["ingredients"])
        return
    print("\n--- Recipe Book ---")
    for recipe in THE_RECIPES:
        print(f"{recipe}. {THE_RECIPES[recipe]['name']}")
    print("x. Quit")
    # print(f"{}. Quit")
    return input("Choose: ").strip().lower()


def show_ingredients(ingredients):
    for ingredient in ingredients:
        print(f"- {ingredient}: {ingredients[ingredient]}{check_type(ingredient)}")


def check_type(ingredient):
    if ingredient in MASS:
        term = " g"
    elif ingredient in VOLUME:
        term = " ml"
    else:
        term = ""
    return term


# TODO 4: create scale_recipe(name, new_servings)
# TODO need to add the scaling math
# TODO Menu loop with options: List recipes, View recipe, Cook recipe, Quit.

def scale_recipe(name, new_servings):
    ingredients = THE_RECIPES[name]["ingredients"]
    recipe_servings = THE_RECIPES[name]["servings"]
    scaled_ingredients = {}
    if new_servings != recipe_servings:
        ratio = new_servings / recipe_servings
        for ingredient in ingredients:
            scaled_ingredients[ingredient] = round((ingredients[ingredient] * ratio),2)
        return scaled_ingredients
    return ingredients


def check_pantry(name, scaled_ingredients):
    for ingredient in scaled_ingredients:
        if scaled_ingredients[ingredient] > pantry[ingredient]:
            return False, ingredient, scaled_ingredients[ingredient], pantry[ingredient]
    return True, None, None, None


def cook_recipe(name, new_servings):
    for ingredient in new_servings:
        pantry[ingredient] = round((pantry[ingredient] - new_servings[ingredient]),2)
    recipe = THE_RECIPES[name]
    print(f"Cooking successful! Enjoy your {recipe['name'].title()} {recipe['emoji']}.")


def star_cooking():
    ## TODO check recipe to see if it exists
    while True:
        try:
            recipe = show_recipes()
            if recipe == "x":
                return "OFF"
            elif recipe == "pantry":
                show_pantry()
                return "ON"
            show_recipes(recipe)
            break
        except KeyError:
            print("That is not on the list!? Try again.")

    while True:
        try:
            servings = int(input("\nHow many servings? "))
            if servings < 1:
                print("Serving needs to be atleast for 1 person.")
                continue
            break
        except ValueError:
            print("Please enter in a whole number.")
    scaled_ingredients = scale_recipe(recipe, servings)
    print("\nScaled ingredients:")
    show_ingredients(scaled_ingredients)

    enough_ingredients, ingredient_name, amount_needed, amount_available = check_pantry(
        recipe, scaled_ingredients
    )
    if enough_ingredients:
        print("Pantry check: all available.")
        cook_recipe(recipe, scaled_ingredients)
    else:
        ingredient_type = check_type(ingredient_name)
        print("Checking pantry...")
        print(
            f"Missing: {ingredient_name} (need {amount_needed}{ingredient_type}, have {amount_available}{ingredient_type})"
        )


# TODO Add quit function to the start cooking
# TODO 5: check for bugs


def main():
    state = "ON"
    while state != "OFF":
        state = star_cooking()
    print("Goodbye!")

if __name__ == "__main__":
    main()
