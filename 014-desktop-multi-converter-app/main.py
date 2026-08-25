import tkinter as tk

BGC = "lavender"
BASE_FONT = ("Helvetica", 32)

## Conversions
### e.g., Miles to Kilometers, Celsius to Fahrenheit, Kilograms to Pounds)


def km_to_ml(num):
    return num * 1.609, "Miles"


def ml_to_km(num):
    return num / 1.609, "Kilometers"


def c_to_f(num):
    return (num * 9 / 5) + 32, "Fahrenheit"


def f_to_c(num):
    return (num - 32) * 5 / 9, "Celsius"


def kg_to_lb(num):
    return num * 2.205, "Pounds"


def lb_to_kg(num):
    return num / 2.205, "Kilograms"


def clear_screen(entry_box, result):
    entry_box.delete(0, tk.END)
    result.config(text=0.00, fg="black")


def check_num(entry_box, result):
    try:
        num = float(entry_box.get())
        return True, num
    except Exception as e:
        result.config(text="Invalid, Enter Number", fg="red")
        return False, None


def calculate_conversion(conversion, entry_box, result):

    check, num = check_num(entry_box, result)
    if check:

        if conversion == "Kilometers to Miles":
            res, c_type = km_to_ml(num)
        elif conversion == "Miles to Kilometers":
            res, c_type = ml_to_km(num)
        elif conversion == "Celsius to Fahrenheit":
            res, c_type = c_to_f(num)
        elif conversion == "Fahrenheit to Celsius":
            res, c_type = f_to_c(num)
        elif conversion == "Kilograms to Pounds":
            res, c_type = kg_to_lb(num)
        elif conversion == "Pounds to Kilograms":
            res, c_type = lb_to_kg()(num)
        clear_screen(entry_box, result)
        result.config(text=f"{res:.2f} {c_type}", fg="blue")


def main():
    root = tk.Tk()
    root.title("Desktop Multi-Converter App")
    root.minsize(1500, 700)
    root.config(padx=200, pady=150, bg=BGC)

    ## select conversion
    conversion_type = tk.Label(root, text="Conversion Type: ", font=BASE_FONT, bg=BGC)
    conversion_type.config(pady=25, padx=20)
    conversion_type.grid(row=2, column=2)

    OPTIONS = [
        "Kilometers to Miles",
        "Miles to Kilometers",
        "Celsius to Fahrenheit",
        "Fahrenheit to Celsius",
        "Kilograms to Pounds",
        "Pounds to Kilograms",
    ]

    conversion_type = tk.StringVar(root)
    conversion_type.set(OPTIONS[0])  # default value

    conversion_menu = tk.OptionMenu(root, conversion_type, *OPTIONS)

    # 1. Change font of the button (the visible selected item)
    conversion_menu.config(font=BASE_FONT)

    # 2. Change font of each item in the dropdown menu
    menu = conversion_menu["menu"]
    for i in range(len(OPTIONS)):
        menu.entryconfig(i, font=BASE_FONT)

    conversion_menu.grid(row=2, column=3)

    # enter value
    enter_value = tk.Label(root, text="Enter Value: ", font=BASE_FONT, bg=BGC)
    enter_value.config(pady=25, padx=20)
    enter_value.grid(row=3, column=2)

    entry_box = tk.Entry(root, font=BASE_FONT)
    entry_box.insert(tk.END, string="Enter Number")
    entry_box.grid(row=3, column=3)

    result = tk.Label(root, text=0.00, font=BASE_FONT, bg=BGC)
    result.config(pady=25, padx=20)
    result.grid(row=5, column=3)

    conversion = conversion_type.get()

    # show results
    result_text = tk.Label(root, text="Result: ", font=BASE_FONT, bg=BGC)
    result_text.config(pady=25, padx=20)
    result_text.grid(row=5, column=2)

    # Buttons

    calculate = tk.Button(
        root,
        text="Calculate",
        font=BASE_FONT,
        command=lambda: calculate_conversion(conversion, entry_box, result),
    )
    calculate.grid(row=4, column=2)

    clear = tk.Button(
        root,
        text="Clear",
        font=BASE_FONT,
        command=lambda: clear_screen(entry_box, result),
    )
    clear.grid(row=4, column=3)

    root.mainloop()


if __name__ == "__main__":
    main()
