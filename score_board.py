from turtle import Turtle,Screen
import random
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("blue")
        self.goto(-40,270)
    def score_board(self,score):
        self.clear()
        self.write(f"Score : {score}",font=("arial",20,"normal"))
        




