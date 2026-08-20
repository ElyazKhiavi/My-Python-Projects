import turtle
from sketch_brain import Sketchy

screen = turtle.Screen()
screen.setup(1500, 1500)
screen.bgcolor("gray20")
turtle.colormode(255)
sketch = Sketchy(screen)


screen.listen()

screen.onkey(fun=sketch.move_forward, key='r')
screen.onkey(fun=sketch.move_backward, key='n')
screen.onkey(fun=sketch.turn_left, key='t')
screen.onkey(fun=sketch.turn_right, key='s')
screen.onkey(fun=sketch.clear_drawing, key='c')
screen.onkey(fun=sketch.change_pen, key='p')
screen.onkey(fun=sketch.pen_up, key='u')
screen.onkey(fun=sketch.pen_down, key='d')
screen.onkey(fun=sketch.quit, key='q')

screen.mainloop()

screen.exitonclick()
