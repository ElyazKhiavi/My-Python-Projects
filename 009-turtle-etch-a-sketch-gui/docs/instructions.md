## Project 9 – Turtle Etch‑A‑Sketch (GUI)

**Based on Day 18 concepts: Turtle graphics, event listeners, screen methods.**

### 📌 Overview

Create an interactive drawing program using Python's `turtle` module. The user controls a turtle on screen using keyboard keys to draw lines, move without drawing, change color, and clear the screen.

---

### 🖥️ Program Flow

1. Set up a turtle screen and a turtle object.
2. Display instructions on the console or as a title.
3. Register key bindings using `screen.onkey()` and `screen.listen()`.
4. The turtle responds to the following keys:
   - `W` – move forward 10 units.
   - `S` – move backward 10 units.
   - `A` – turn left 10 degrees.
   - `D` – turn right 10 degrees.
   - `C` – clear drawing and reset turtle to center.
   - `R` – change pen color to a random color.
   - `U` – pen up (stop drawing).
   - `P` – pen down (start drawing).
5. The screen remains open until the user clicks the window or presses `q` to quit.

**Important:** Use `turtle.Turtle()` and `turtle.Screen()`.

---

### 🧱 Structure (no OOP required, but you can use functions)

Define functions for each action, then bind them to keys:

```python
def move_forward():
    t.forward(10)

def move_backward():
    t.backward(10)

def turn_left():
    t.left(10)

def turn_right():
    t.right(10)

def clear_screen():
    t.clear()
    t.penup()
    t.home()
    t.pendown()

def change_color():
    colors = ["red", "blue", "green", "orange", "purple", "pink", "cyan"]
    t.color(random.choice(colors))

def pen_up():
    t.penup()

def pen_down():
    t.pendown()

def quit_program():
    screen.bye()
```

Register:

```python
screen.onkey(move_forward, "w")
screen.onkey(move_backward, "s")
screen.onkey(turn_left, "a")
screen.onkey(turn_right, "d")
screen.onkey(clear_screen, "c")
screen.onkey(change_color, "r")
screen.onkey(pen_up, "u")
screen.onkey(pen_down, "p")
screen.onkey(quit_program, "q")
screen.listen()
screen.mainloop()
```

---

### 🧪 Edge Cases

- Multiple key presses: turtle should respond to held keys? `onkey` only triggers once per press. For continuous movement, you'd need `onkeypress` (which is similar but may repeat). Use `onkey` and hold keys may not repeat automatically on all systems; that's acceptable.
- Screen close button: `mainloop` handles it.
- Color change: random from list.

---

### 📟 Expected Output

There is no text output besides window title. The turtle moves and draws lines when you press keys. The window title can be set with `screen.title("Turtle Etch‑A‑Sketch")`.

---

### ✅ Evaluation Criteria

- Program runs without errors.
- Key bindings all work.
- Turtle draws lines, changes color, clear works.
- No global turtle object outside functions? It's fine to have `t` and `screen` as global, but if you use functions, you must reference them. Could also define inside `main` and pass to functions, but global is acceptable for this small script.
- Code is clean and commented.

---
