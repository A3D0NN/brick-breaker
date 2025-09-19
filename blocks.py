from turtle import Turtle


class Block(Turtle):
    def __init__(self, coordinates):
        super().__init__()
        self.shape("square")
        self.penup()
        self.goto(coordinates)
        self.shapesize(stretch_len=5, stretch_wid=2)
        self.is_hit = False

    def hit(self):
        self.is_hit = True
        self.hideturtle()





