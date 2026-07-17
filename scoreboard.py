from turtle import Turtle


class Scoreboard(Turtle):
	def __init__(self):
		super().__init__()
		self.color("white")
		self.penup()
		self.hideturtle()
		self.r_score = 0
		self.l_score = 0
		self.update_score()

	def update_score(self):
		self.clear()
		self.goto(-100, 200)
		self.write(self.l_score, align="center", font=("Arial", 48, "bold"))
		self.goto(100, 200)
		self.write(self.r_score, align="center", font=("Arial", 48, "bold"))

	def increase_l_score(self):
		self.l_score += 1
		self.update_score()

	def increase_r_score(self):
		self.r_score += 1
		self.update_score()

	def game_over(self, winner):
		self.goto(0, 0)
		self.write(
			f"{winner} Wins!",
			align="center",
			font=("Arial", 36, "bold")
		)

	def quit_game(self):
		self.goto(0, 0)
		self.write(
			f"Exit Game",
			align="center",
			font=("Arial", 36, "bold")
		)
