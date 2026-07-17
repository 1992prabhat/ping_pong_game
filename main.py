from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
from divider import Divider
from controlls import Controls
import time

WINNING_SCORE = 5

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("PONG")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

divider = Divider()
controls = Controls()
screen.update()

ball = Ball()
scoreboard = Scoreboard()

screen.listen()

# Right Paddle movement
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")

# Left Paddle movement
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

paused = False
game_is_on = True

def toggle_pause():
    global paused
    paused = not paused

def quit_game():
    global game_is_on
    game_is_on = False
    scoreboard.quit_game()

screen.onkey(toggle_pause, "p")
screen.onkey(quit_game, "q")

while game_is_on:
    if paused:
        screen.update()
        time.sleep(0.05)
        continue
    time.sleep(ball.ball_speed)
    screen.update()
    ball.move()

    # Detect collision with wall.
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # Detect collision with paddle
    right_collision = (
        ball.distance(r_paddle) < 50 and ball.xcor() > 320
    )

    left_collision = (
        ball.distance(l_paddle) < 50 and ball.xcor() < -320
    )
    if right_collision or left_collision:
        ball.bounce_x()

    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.increase_l_score()
        screen.update()
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.increase_r_score()
        screen.update()

    if scoreboard.l_score == WINNING_SCORE:
        scoreboard.game_over("Left Player")
        game_is_on = False
    if scoreboard.r_score == WINNING_SCORE:
        scoreboard.game_over("Right Player")
        game_is_on = False


screen.exitonclick()
