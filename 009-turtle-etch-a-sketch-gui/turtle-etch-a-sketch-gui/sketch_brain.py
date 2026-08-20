import turtle
import random


class Sketchy(turtle.Turtle):
    def __init__(self, screen):
        super().__init__()
        self.screen = screen
        self.shapesize(4)
        self.pensize(10)
        self.color(self.get_random_rgb())

    def get_random_rgb(self):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        return (r, g, b)

    # ______Turtle Actions_____
    def move_forward(self):
        self.fd(20)

    def move_backward(self):
        self.fd(-20)

    def turn_left(self):
        self.lt(10)

    def turn_right(self):
        self.rt(10)

    def clear_drawing(self):
        self.clear()
        self.pen_up()
        self.home()
        self.pen_down()

    def change_pen(self):
        self.color(self.get_random_rgb())

    def pen_up(self):
        self.penup()

    def pen_down(self):
        self.pendown()
    
    def quit(self):
        turtle.bye()
        print("BYE!")
