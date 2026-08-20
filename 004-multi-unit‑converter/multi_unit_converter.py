# ------------------------------------------------------------------
# Multi-Converter: Temperature, Distance, Weight
# ------------------------------------------------------------------
# This program lets the user pick a conversion category,
# enter a direction, and then input a number to convert.
# After each conversion, the user can do another conversion
# of the same type or return to the main menu.
# ------------------------------------------------------------------

# ---------- Conversion functions (each returns a float) ----------

def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit."""
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5/9

def km_to_miles(km):
    """Convert kilometres to miles."""
    return km / 1.60934

def miles_to_km(miles):
    """Convert miles to kilometres."""
    return miles * 1.60934

def kg_to_lbs(kg):
    """Convert kilograms to pounds."""
    return kg * 2.2

def lbs_to_kg(lbs):
    """Convert pounds to kilograms."""
    return lbs / 2.2


# ---------- Input validation ----------

def get_valid_number(prompt):
    """
    Keep asking the user for a number until a valid float is entered.
    Returns the float.
    """
    while True:
        user_input = input(prompt).strip()
        try:
            # Try to convert the string to a float
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid number.")


# ---------- Helper to run a conversion category ----------

def run_conversion(category_name, unit1, unit2, func_1_to_2, func_2_to_1):
    """
    category_name  : name of the category (e.g. "Temperature")
    unit1, unit2   : the two units (e.g. "Celsius", "Fahrenheit")
    func_1_to_2    : function that converts from unit1 to unit2
    func_2_to_1    : function that converts from unit2 to unit1
    """
    while True:
        # Ask for conversion direction
        direction = input(f"Convert: {unit1} to {unit2} (1) or {unit2} to {unit1} (2)? ")
        if direction == "1":
            value = get_valid_number(f"Enter {unit1}: ")
            result = func_1_to_2(value)
            print(f"{value} {unit1} = {result:.2f} {unit2}")
        elif direction == "2":
            value = get_valid_number(f"Enter {unit2}: ")
            result = func_2_to_1(value)
            print(f"{value} {unit2} = {result:.2f} {unit1}")
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue  # ask again for direction

        # Ask if the user wants another conversion of the same type
        again = input("Do you want another conversion of the same type? (y/n): ").strip().lower()
        if again != "y":
            break  # go back to the main menu


# ---------- Main menu ----------

def main():
    while True:
        print("\n" + "-" * 30)
        print("Converter")
        print("1. Temperature")
        print("2. Distance")
        print("3. Weight")
        print("4. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            run_conversion(
                "Temperature",
                "Celsius", "Fahrenheit",
                celsius_to_fahrenheit,
                fahrenheit_to_celsius
            )
        elif choice == "2":
            run_conversion(
                "Distance",
                "Kilometers", "Miles",
                km_to_miles,
                miles_to_km
            )
        elif choice == "3":
            run_conversion(
                "Weight",
                "Kilograms", "Pounds",
                kg_to_lbs,
                lbs_to_kg
            )
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 4.")


# Start the program
if __name__ == "__main__":
    main()