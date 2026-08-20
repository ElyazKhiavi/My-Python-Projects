# main.py
# --------
# Entry point for the Turtle Etch-A-Sketch program.
# Sets up the screen, creates a Sketchy turtle, and binds keys.

import turtle
from sketch_brain import Sketchy

# -------------------------------
# Key bindings (Dvorak layout)
# Change these to match your keyboard if needed.
# -------------------------------
KEY_FORWARD = "r"       # move forward
KEY_BACKWARD = "n"      # move backward
KEY_LEFT = "t"          # turn left
KEY_RIGHT = "s"         # turn right
KEY_CLEAR = "c"         # clear drawing and reset
KEY_COLOR = "p"         # change pen color
KEY_PEN_UP = "u"        # pen up
KEY_PEN_DOWN = "d"      # pen down
KEY_QUIT = "q"          # quit

# QWERTY alternative (comment out Dvorak block above and uncomment these)
# KEY_FORWARD = "w"
# KEY_BACKWARD = "s"
# KEY_LEFT = "a"
# KEY_RIGHT = "d"
# KEY_CLEAR = "c"
# KEY_COLOR = "r"
# KEY_PEN_UP = "u"
# KEY_PEN_DOWN = "p"
# KEY_QUIT = "q"


def main():
    """Set up the screen, turtle, and key bindings, then start the app."""
    # Create the turtle screen
    screen = turtle.Screen()
    screen.setup(1500, 1500)
    screen.bgcolor("gray20")
    screen.title("Turtle Etch-A-Sketch")
    screen.colormode(255)   # enable 0-255 RGB values

    # Create the drawing turtle
    sketch = Sketchy(screen)

    # Listen for key presses
    screen.listen()

    # Bind keys to the Sketchy methods
    screen.onkey(fun=sketch.move_forward, key=KEY_FORWARD)
    screen.onkey(fun=sketch.move_backward, key=KEY_BACKWARD)
    screen.onkey(fun=sketch.turn_left, key=KEY_LEFT)
    screen.onkey(fun=sketch.turn_right, key=KEY_RIGHT)
    screen.onkey(fun=sketch.clear_drawing, key=KEY_CLEAR)
    screen.onkey(fun=sketch.change_pen, key=KEY_COLOR)
    screen.onkey(fun=sketch.pen_up, key=KEY_PEN_UP)
    screen.onkey(fun=sketch.pen_down, key=KEY_PEN_DOWN)
    screen.onkey(fun=sketch.quit, key=KEY_QUIT)

    # Start the main loop; window closes when 'q' is pressed or user clicks close.
    screen.mainloop()


if __name__ == "__main__":
    main()