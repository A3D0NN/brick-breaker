from turtle import Screen, Turtle
import time
from paddle import Paddle
from ball import Ball
from blocks import Block
from scoreboard import Scoreboard

game_over = False

screen = Screen()
screen.listen(1)
screen.tracer(0)

paddle = Paddle()

ball = Ball()

scoreboard = Scoreboard((350, 280))

blocks = []
for i in range(0, 250, 50):
    for j in range(-220, 300, 110):
        blocks.append(Block((j, i)))

game_guy_idk = Turtle()
game_guy_idk.penup()
game_guy_idk.hideturtle()

screen.onkeypress(paddle.go_right, "Right")
screen.onkeypress(paddle.go_left, "Left")

won = False

while not game_over:
    screen.update()
    ball.moving()
    time.sleep(ball.move_speed)
    if ball.xcor() > 350 or ball.xcor() < - 350:
        ball.bounce_2()
    if (ball.ycor() > 300) or (ball.distance(paddle.xcor(), paddle.ycor()) < 60 and ball.ycor() < paddle.ycor() + 20): #
        ball.bounce()
    for block in blocks:
        if ball.distance(block.xcor(), block.ycor()) < 60:
            block.hit()
            scoreboard.increase_score()
            ball.bounce()
            blocks.remove(block)
    if ball.ycor() < -310:
        game_over = True

    if scoreboard.score == 25:
        game_over = True
        won = True


if won:
    game_guy_idk.goto(0, -150)
    game_guy_idk.color("green")
    game_guy_idk.write(arg="You Won!", align="center", font=("calibri", 75, "bold"))
else:
    game_guy_idk.goto(0, -150)
    game_guy_idk.color("red")
    game_guy_idk.write(arg="You Lost!", align="center", font=("calibri", 75, "bold"))

screen.update()

screen.mainloop()