from turtle import Turtle,Screen
import random
class Apple(Turtle):
    def __init__(self):
        super().__init__() 
        self.color("red")
        self.shape("circle")
        self.shapesize(0.5,0.5)
        self.penup()
    def apple_maker(self):
        screen=Screen()
        screen.tracer()
        x=random.randint(0,260)
        y=random.randint(0,260)
        self.goto(x,y)
        screen.update()
        return x,y






