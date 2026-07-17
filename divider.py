from turtle import Turtle

class Divider(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("white")
        self.penup()
        self.speed("fastest")
        self.goto(0, 300)
        self.setheading(270)

        for _ in range(30):
            self.pendown()
            self.forward(10)
            self.penup()
            self.forward(10)