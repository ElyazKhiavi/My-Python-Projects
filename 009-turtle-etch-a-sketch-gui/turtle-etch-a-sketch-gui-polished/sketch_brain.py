# sketchBrain.py
# ---------------
# Contains the Sketchy class, which extends turtle.Turtle.
# All drawing actions and pen controls are methods of this class.

import turtle
import random


class Sketchy(turtle.Turtle):
    """A turtle with custom drawing actions for Etch-A-Sketch."""

    def __init__(self, screen):
        super().__init__()          # initialise the turtle
        self.screen = screen        # keep a reference to the screen
        self.shapesize(4)           # make the turtle bigger
        self.pensize(10)            # thicker drawing line
        self.color(self.get_random_rgb())  # start with a random color

    def get_random_rgb(self):
        """
        Generate a random RGB color tuple.
        Values are 0-255 because screen.colormode(255) is set in main.py.
        """
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        return (r, g, b)

    # ----- Turtle Actions -----

    def move_forward(self):
        """Move the turtle forward 20 units."""
        self.forward(20)

    def move_backward(self):
        """Move the turtle backward 20 units."""
        self.backward(20)

    def turn_left(self):
        """Turn the turtle left by 10 degrees."""
        self.left(10)

    def turn_right(self):
        """Turn the turtle right by 10 degrees."""
        self.right(10)

    def clear_drawing(self):
        """Clear the drawing, reset turtle to center, and continue drawing."""
        self.clear()
        self.penup()
        self.home()
        self.pendown()

    def change_pen(self):
        """Change the pen color to a new random RGB color."""
        self.color(self.get_random_rgb())

    def pen_up(self):
        """Stop drawing (lift the pen)."""
        self.penup()

    def pen_down(self):
        """Start drawing (lower the pen)."""
        self.pendown()

    def quit(self):
        """Close the turtle graphics window."""
        self.screen.bye()
        print("Goodbye!")