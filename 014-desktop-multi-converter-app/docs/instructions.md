## Project 14 – Desktop Multi-Converter App (🟡 Medium)

**Based on Day 27 concepts: Tkinter GUI basics (`Tk`, `Label`, `Button`, `Entry`), layout management (`pack` or `grid`), event handling (`command`), and using `*args`/`**kwargs` to create dynamic UI helper functions.**

**Difficulty:** 🟡 Medium  
**Estimated Time:** 1h 30m – 2h  
**Concepts:** Initializing a Tkinter window, binding functions to button clicks, taking user input from `Entry` widgets, updating `Label` widgets dynamically, and passing variable keyword arguments (`**kwargs`) to standard Tkinter objects.

**Description:**  
You are building a desktop application with a graphical user interface. The app acts as a multi-converter. The user selects a conversion type (e.g., Miles to Kilometers, Celsius to Fahrenheit, Kilograms to Pounds), enters a value, clicks "Calculate", and sees the result instantly on the screen. 

To meet the `**kwargs` requirement of Day 27, you will write a helper function to generate Tkinter labels dynamically, allowing you to pass different font sizes, colors, and padding arguments without repeating code.

**Key Concepts to Practice:**
- `window = tk.Tk()` and `window.mainloop()`
- Creating widgets: `tk.Label()`, `tk.Button()`, `tk.Entry()`
- Layout: `widget.grid(row=, column=)` or `widget.pack()`
- Retrieving input: `entry.get()` (returns a string, so you must cast to `float`)
- Updating UI: `label.config(text="New Result")` or using `tk.StringVar()`
- **`**kwargs` usage:** Creating a reusable function like `create_label(text, **kwargs)` that passes any extra formatting (like `fg="blue", font=("Arial", 14, "bold")`) directly into the `tk.Label`.

**Suggested File Structure:**
- `main.py` - Contains the Tkinter window setup, UI layout, helper functions, and conversion logic.

**UI Layout Mockup:**
```text
+---------------------------------------+
|         Desktop Multi-Converter       |
|                                       |
| Conversion Type: [ Miles to Km    ▼ ] |  <-- (Use 3 Buttons or a Tkinter OptionMenu)
|                                       |
| Enter Value:    [ 10           ]      |
|                                       |
|       [ Calculate ]  [ Clear ]        |
|                                       |
| Result: 16.09 Kilometers              |
+---------------------------------------+
```

**Acceptance Criteria:**
1. **Window Setup:** Initialize a Tkinter window with a minimum size (e.g., `300x250`) and a title ("Multi-Converter App").
2. **`**kwargs` Helper Function:** Write a function named `create_label(parent, text, **kwargs)`. This function should create a `tk.Label`, set its text, apply any keyword arguments passed to it (like `fg`, `bg`, `padx`, `pady`), and return the label object. Use this function to build all the labels in your app.
3. **Input Field:** Provide an `tk.Entry` widget for the user to type the numeric value.
4. **Conversion Logic:** Include a dropdown (`tk.OptionMenu`) or three separate buttons to select the conversion type (Miles->Km, C->F, Kg->Lbs). 
5. **Calculate Button:** A button that, when clicked, grabs the entry value, converts it using `float()`, performs the correct math based on the selected conversion, and updates the Result label. 
6. **Error Handling:** If the user clicks "Calculate" but the entry is empty or contains letters (e.g., "abc"), catch the `ValueError` and update the Result label to say "Error: Invalid input".
7. **Clear Button:** A button that clears the Entry field and resets the Result label to "0.00".

**Example Conversion Logic (for your reference):**
- Miles -> Km: `miles * 1.60934`
- Celsius -> Fahrenheit: `(c * 9/5) + 32`
- Kg -> Lbs: `kg * 2.20462`

**Tips for Success:**
- Use `tk.StringVar()` if you decide to use an `OptionMenu` for the dropdown. 
- Remember that `entry.get()` always returns a string. You *must* wrap it in `float()` before doing math.
- When using the `grid` layout manager, `columnspan` is useful if you want a label or button to stretch across multiple columns.