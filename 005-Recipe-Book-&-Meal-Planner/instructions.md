# Project 1: Recipe Book & Meal Planner
Build a program that manages recipes using nested dictionaries.  
The user can view recipes, scale them by servings, and check if they have enough pantry ingredients.

## Requirements
- `recipes` dict: each key is recipe name. Value is a nested dict:
  ```python
  {
    "servings": 4,
    "ingredients": {"flour": 250, "sugar": 100, "eggs": 2}
  }
  ```
- `pantry` dict: ingredient name → quantity available.
- Functions:
  - `show_recipes()` – list all recipe names.
  - `show_recipe(name)` – print servings and ingredients.
  - `scale_recipe(name, new_servings)` – returns scaled ingredient dict.
  - `check_pantry(name, scaled_ingredients)` – compares to pantry, prints missing/sufficient items.
  - `cook_recipe(name, new_servings)` – if enough pantry, deduct quantities and print success.
- Menu loop with options: List recipes, View recipe, Cook recipe, Quit.
- Use `while True` and input validation (e.g., `int()` for servings, handle non‑digit gracefully with a re‑prompt).

## Sample Output
```
--- Recipe Book ---
1. Pancakes
2. Cookies
3. Quit
Choose: 1

Pancakes (serves 4):
- flour: 250 g
- sugar: 100 g
- eggs: 2

How many servings? 8
Scaled ingredients:
- flour: 500 g
- sugar: 200 g
- eggs: 4

Checking pantry...
Missing: eggs (need 4, have 2)
Not enough ingredients.
```
```
--- Recipe Book ---
1. Pancakes
2. Cookies
3. Quit
Choose: 2

Cookies (serves 12):
- flour: 300 g
- butter: 200 g
- sugar: 150 g

How many servings? 6
Scaled ingredients:
- flour: 150 g
- butter: 100 g
- sugar: 75 g

Pantry check: all available.
Cooking successful! Enjoy your Cookies.
```

---****