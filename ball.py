from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.goto(y=-280, x=0)
        self.setheading(37.5)
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.08

    def moving(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce(self):
        self.y_move *= -1

    def bounce_2(self):
        self.x_move *= -1
        self.move_speed *= 0.95

    def reset(self):
        self.move_speed = 0.1
        self.goto(y=-280, x=0)
        self.y_move *= -1
        self.x_move *= -1

