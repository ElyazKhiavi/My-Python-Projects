## 🧪 Day 10 Project Prompts

Now, to reinforce functions that **return values**, try one of these:

### 🔹 Project 1: Multi‑Converter

- Write functions: `c_to_f(c)`, `f_to_c(f)`, `km_to_miles(km)`, `miles_to_km(miles)`, `kg_to_lbs(kg)`, `lbs_to_kg(lbs)`. Each returns a float.
- Menu lets user pick conversion type, then input value. Display result.
- After each conversion, ask "again?" or "back to menu".
- Use your `is_float` for numeric input.
- Keep running until user quits.

Build a program that converts between different units. The user picks a conversion type, enters a value, and gets the result.

**Requirements:**

- Create a function for each conversion that **returns** the converted value (e.g., `celsius_to_fahrenheit(c)` returns `float`).
- Conversion types: temperature (C ↔ F), distance (km ↔ miles), weight (kg ↔ lbs). At least three pairs.
- A menu lets the user choose the conversion. Keep showing the menu until they quit.
- After each conversion, ask if they want to convert another value of the same type, or go back to the main menu.
- Use your input‑validation skills (like `is_float`) to ensure numbers are entered.

**Example:**

```
Converter
1. Temperature
2. Distance
3. Weight
4. Quit
Choose: 1
Convert: Celsius to Fahrenheit (1) or Fahrenheit to Celsius (2)? 1
Enter Celsius: 100
100°C = 212.0°F
Convert another? (y/n): n
```
