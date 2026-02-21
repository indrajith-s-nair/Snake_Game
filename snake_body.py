from turtle import Turtle,Screen
import random
class Snake():  
    def __init__(self):
        self.snake=[]
        self.coordinates=[(0,0),(0,-20),(0,-40)]
    def snake_body(self):
        screen=Screen()
        screen.tracer()
        for i in range(0,3,1):
            tim=Turtle()
            tim.color("white")
            tim.shape("square")
            tim.left(90)
            tim.speed(0)
            tim.penup()
            tim.goto(self.coordinates[i])
            self.snake.append(tim)
        screen.update()    
        return self.snake
    def snake_movement(self):
        screen=Screen()
        screen.tracer()
        for i in range(len(self.snake)-1,0,-1):
            self.snake[0].forward(1)
            x=self.snake[i-1].xcor()
            y=self.snake[i-1].ycor()
            self.snake[i].goto(x,y)
        self.snake[0].forward(10)
        screen.update()
    def segment_adder(self):
        screen=Screen()
        screen.tracer()
        tim=Turtle()
        tim.penup()
        tim.hideturtle()
        tim.goto(self.snake[-1].position())
        tim.color("white")
        tim.shape("square")
        tim.left(90)
        tim.speed(0)
        tim.showturtle()
        self.snake.append(tim)
        screen.update()
    def condition_check(self):
        
        body=self.snake[1:]
        for i in body:
            if self.snake[0].distance(i)<10:
                return False
        return True    