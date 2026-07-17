from turtle import Turtle

MOVE_DISTANCE = 10
INITIAL_SPEED = 0.1
SPEED_INCREMENT = 0.9

class Ball(Turtle):
	def __init__(self):
		super().__init__()

		self.shape("circle")
		self.color("red")
		self.penup()
		self.x_move = MOVE_DISTANCE
		self.y_move = MOVE_DISTANCE
		self.ball_speed = INITIAL_SPEED

	def move(self):
		new_x = self.xcor() + self.x_move
		new_y = self.ycor() + self.y_move
		self.goto(new_x, new_y)

	# Detect collision and bounce the ball
	def bounce_y(self):
		self.y_move *= -1
		self.ball_speed *= SPEED_INCREMENT

	def bounce_x(self):
		self.x_move *= -1
		self.ball_speed *= SPEED_INCREMENT

		if self.x_move > 0:
			self.setx(self.xcor() + MOVE_DISTANCE)
		else:
			self.setx(self.xcor() - MOVE_DISTANCE)

	def reset_position(self):
		self.goto(0, 0)
		self.ball_speed = INITIAL_SPEED
		self.bounce_x()


