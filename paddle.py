from turtle import Turtle

TOP = 250
BOTTOM = -250
MOVE_DISTANCE = 20

class Paddle(Turtle):
	def __init__(self, position):
		super().__init__()

		self.position = position
		self.create_paddle()


	def create_paddle(self):
		self.color("white")
		self.shape("square")
		self.penup()
		self.speed("fastest")
		self.goto(self.position)
		self.shapesize(stretch_wid=6, stretch_len=1)

	def go_up(self):
		if self.ycor() < TOP:
			self.sety(self.ycor() + MOVE_DISTANCE)

	def go_down(self):
		if self.ycor() > BOTTOM:
			self.sety(self.ycor() - MOVE_DISTANCE)