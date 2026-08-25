# Desktop Multi-Converter App

> ⏱️ **Time Spent Coding:** `1h 27m`

## Core Concepts
- **Tkinter Basics**: Initializing a GUI window (`tk.Tk()`), running the event loop (`mainloop()`), and using widgets like `Label`, `Button`, `Entry`, and `OptionMenu`.
- **Layout Management**: Using the `.grid()` system (rows and columns) to align UI elements, alongside `sticky`, `padx`, and `pady` for clean formatting.
- **Dynamic Variable Capture**: Using `tk.StringVar()` with `OptionMenu` to create a dropdown, and calling `.get()` inside the event handler to capture the user's choice at runtime.
- **`**kwargs` in UI Builders**: Creating a reusable `create_label(parent, text, **kwargs)` function to pass arbitrary formatting arguments (like `fg`, `bg`, `font`) directly into Tkinter objects, reducing code repetition.

## Solved Problems & Bugs
1. **Static Dropdown Value Bug**:
   - *Problem*: Calling `conversion_type.get()` before the main loop and passing the string to the lambda meant the converter always used the initially loaded option, ignoring user changes.
   - *Solution*: Passed the `conversion_var` object itself into the `validate_and_convert` function, calling `.get()` *inside* the handler to read the current dropdown state dynamically.
2. **Missing `**kwargs` Implementation**:
   - *Problem*: Initial drafts manually configured each label, missing the project requirement to use a dynamic helper function.
   - *Solution*: Implemented `create_label(parent, text, **kwargs)` which passes all extra keyword arguments straight into `tk.Label()`.
3. **Redundant Clearing Logic**:
   - *Problem*: The calculate function briefly cleared the screen before showing the new result, causing a flicker.
   - *Solution*: Removed the `clear_screen` call from the calculate logic; the calculate function now directly updates the result label with the new value.

## Syntax & Examples
**Using `**kwargs` for dynamic widget creation:**
```python
def create_label(parent, text, **kwargs):
    return tk.Label(parent, text=text, **kwargs)

create_label(root, text="Result: ", font=BASE_FONT, bg="lavender").grid(...)
```

**Capturing dropdown values dynamically:**
```python
conversion_var = tk.StringVar(root)
conversion_menu = tk.OptionMenu(root, conversion_var, *OPTIONS)

def validate_and_convert(entry_box, result_label, conversion_var):
    conversion_type = conversion_var.get() # Captured at button click
```
