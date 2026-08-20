# Recipe Book & Meal Planner

> ⏱️ **Time Spent Coding:** `~2h`

## Core Concepts

- **Nested Dictionaries**: Storing complex data (recipes) where values are also dictionaries containing servings and ingredient lists.
- **Module Separation**: Moving data (`recipes.py`) into a separate file and importing it, keeping the logic file clean.
- **State Machines**: Using a `state` variable (`"ON"`, `"OFF"`) to control the main loop and sub-menus.
- **Data Immutability**: Using `.copy()` on dictionaries when scaling recipes to prevent accidental modification of the original base recipe data.

## Syntax & Examples

**Iterating through nested dictionaries:**

```python
for key, data in THE_RECIPES.items():
    print(f"{key}. {data['name']} {data['emoji']}")
```

**Safe math with scaling and rounding:**

```python
ratio = new_servings / base_servings
scaled[ingredient] = round(amount * ratio, 2)
```

**Returning multiple values from a function:**

```python
def check_pantry(recipe_key, scaled_ingredients):
    # ...
    return False, ingredient, amount_needed, amount_available
```

## Review Points

- **Unit Categorization**: Used lists (`MASS`, `VOLUME`, `COUNT`) to dynamically append the correct unit (`g`, `ml`, or `''`) to output strings.
- **Data Mutation**: The `cook_recipe` function permanently deducts ingredients from the `pantry` dictionary. If the program runs continuously, the pantry will eventually run out.
- **Error Handling**: Used `try/except ValueError` to gracefully handle non-integer inputs when asking for servings.
