from turtle import Turtle

class Controls(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")

        self.goto(0, -280)
        self.write(
            "Left: W/S    Right: ↑/↓    Pause: P    Quit: Space",
            align="center",
            font=("Arial", 12, "normal")
        )