from turtle import Turtle


class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.penup()
        self.shapesize(stretch_len=5, stretch_wid=0.5)
        self.goto(y=-300, x=0)

    def go_right(self):
        if self.xcor() < 325:
            new_x = self.xcor() + 20
            self.goto(new_x, self.ycor())

    def go_left(self):
        if self.xcor() > -325:
            new_x = self.xcor() - 20
            self.goto(new_x, self.ycor())
