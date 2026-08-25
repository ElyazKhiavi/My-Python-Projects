import tkinter as tk

# ---------- UI Constants ----------
BGC = "lavender"
BASE_FONT = ("Helvetica", 20)   # Slightly smaller for better fit

# ---------- Conversion Functions ----------
def km_to_miles(km):
    """Convert kilometers to miles."""
    return km * 0.621371, "Miles"

def miles_to_km(miles):
    """Convert miles to kilometers."""
    return miles * 1.60934, "Kilometers"

def c_to_f(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32, "Fahrenheit"

def f_to_c(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9, "Celsius"

def kg_to_lbs(kg):
    """Convert kilograms to pounds."""
    return kg * 2.20462, "Pounds"

def lbs_to_kg(lbs):
    """Convert pounds to kilograms."""
    return lbs / 2.20462, "Kilograms"

# ---------- Helper Function (uses **kwargs) ----------
def create_label(parent, text, **kwargs):
    """
    Create a tk.Label with the given text and any extra formatting options.
    kwargs can include font, fg, bg, padx, pady, etc.
    Returns the created label.
    """
    label = tk.Label(parent, text=text, **kwargs)
    return label

# ---------- GUI Logic ----------
def clear_screen(entry_box, result_label):
    """Clear the entry field and reset result label to 0.00."""
    entry_box.delete(0, tk.END)
    result_label.config(text="0.00", fg="black")

def validate_and_convert(entry_box, result_label, conversion_var):
    """
    Retrieve user input, validate it, perform the selected conversion,
    and update the result label.
    """
    user_input = entry_box.get().strip()
    if not user_input:
        result_label.config(text="Error: Input is empty", fg="red")
        return

    try:
        value = float(user_input)
    except ValueError:
        result_label.config(text="Error: Invalid input", fg="red")
        return

    conversion_type = conversion_var.get()
    if conversion_type == "Kilometers to Miles":
        result, unit = km_to_miles(value)
    elif conversion_type == "Miles to Kilometers":
        result, unit = miles_to_km(value)
    elif conversion_type == "Celsius to Fahrenheit":
        result, unit = c_to_f(value)
    elif conversion_type == "Fahrenheit to Celsius":
        result, unit = f_to_c(value)
    elif conversion_type == "Kilograms to Pounds":
        result, unit = kg_to_lbs(value)
    elif conversion_type == "Pounds to Kilograms":
        result, unit = lbs_to_kg(value)   # FIXED: previously km_to_ml
    else:
        result_label.config(text="Error: Unknown conversion", fg="red")
        return

    result_label.config(text=f"{result:.2f} {unit}", fg="blue")

# ---------- Main Window Setup ----------
def main():
    root = tk.Tk()
    root.title("Desktop Multi-Converter App")
    root.minsize(600, 300)   # Reasonable minimum size
    root.config(padx=50, pady=30, bg=BGC)

    # Conversion type label
    create_label(root, text="Conversion Type: ", font=BASE_FONT, bg=BGC).grid(row=0, column=0, sticky="e", pady=10)

    # Dropdown for conversion types
    OPTIONS = [
        "Kilometers to Miles",
        "Miles to Kilometers",
        "Celsius to Fahrenheit",
        "Fahrenheit to Celsius",
        "Kilograms to Pounds",
        "Pounds to Kilograms",
    ]
    conversion_var = tk.StringVar(root)
    conversion_var.set(OPTIONS[0])   # default value

    conversion_menu = tk.OptionMenu(root, conversion_var, *OPTIONS)
    conversion_menu.config(font=BASE_FONT, bg="white")
    menu = conversion_menu["menu"]
    for i in range(len(OPTIONS)):
        menu.entryconfig(i, font=BASE_FONT)
    conversion_menu.grid(row=0, column=1, sticky="w", pady=10)

    # Entry label
    create_label(root, text="Enter Value: ", font=BASE_FONT, bg=BGC).grid(row=1, column=0, sticky="e", pady=10)

    # Entry box
    entry_box = tk.Entry(root, font=BASE_FONT, width=15)
    entry_box.grid(row=1, column=1, sticky="w", pady=10)

    # Result label
    create_label(root, text="Result: ", font=BASE_FONT, bg=BGC).grid(row=3, column=0, sticky="e", pady=10)
    result_label = create_label(root, text="0.00", font=BASE_FONT, bg=BGC, fg="black")
    result_label.grid(row=3, column=1, sticky="w", pady=10)

    # Buttons
    calculate_btn = tk.Button(
        root,
        text="Calculate",
        font=BASE_FONT,
        command=lambda: validate_and_convert(entry_box, result_label, conversion_var)
    )
    calculate_btn.grid(row=2, column=0, sticky="e", padx=5, pady=10)

    clear_btn = tk.Button(
        root,
        text="Clear",
        font=BASE_FONT,
        command=lambda: clear_screen(entry_box, result_label)
    )
    clear_btn.grid(row=2, column=1, sticky="w", padx=5, pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()