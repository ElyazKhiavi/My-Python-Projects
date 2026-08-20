# Turtle Etch-A-Sketch GUI

> ⏱️ **Time Spent Coding:** `~45m`

## Core Concepts

- **Class Inheritance**: Extending built-in modules by subclassing `turtle.Turtle` to create a custom `Sketchy` class with its own drawing methods.
- **Event-Driven Programming**: Using `screen.listen()` and `screen.onkey()` to bind keyboard inputs to specific object methods.
- **RGB Color Model**: Switching the screen to `colormode(255)` to generate random RGB tuples for dynamic pen colors.
- **Configuration Management**: Extracting keybindings into global constants at the top of the file to easily switch between Dvorak and QWERTY layouts.

## Solved Problems & Bugs

1. **Global Function Clutter**:
   - _Problem_: Standard turtle scripts use global functions that mutate a global turtle object, which gets messy.
   - _Solution_: Created a `Sketchy` class inheriting from `turtle.Turtle`. All actions (`move_forward`, `clear_drawing`, etc.) are encapsulated methods.
2. **Unreachable Exit Code**:
   - _Problem_: `screen.exitonclick()` placed after `screen.mainloop()` was unreachable when quitting via the 'q' key (`turtle.bye()`).
   - _Solution_: Removed `exitonclick()`. The window now cleanly exits via the 'q' key or the native window close button.
3. **Screen Reference in Class**:
   - _Problem_: The `Sketchy` class needed to call `bye()` on the screen to quit, but didn't have access to it.
   - _Solution_: Passed the `screen` object into the `Sketchy` constructor (`__init__`) and stored it as `self.screen`.

## Syntax & Examples

**Inheriting from a built-in module:**

```python
class Sketchy(turtle.Turtle):
    def __init__(self, screen):
        super().__init__()
        self.screen = screen
        self.pensize(10)
```

**Binding keys to object methods:**

```python
screen.listen()
screen.onkey(fun=sketch.move_forward, key=KEY_FORWARD)
```
