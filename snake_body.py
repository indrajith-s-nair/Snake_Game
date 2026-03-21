from turtle import Turtle
class Snake():
    def __init__(self):
        self.snake=[]
        self.coordinates=[(0,0),(0,-20),(0,-40)]
    def snake_body(self):
        for i in range(len(self.coordinates)):
            tim=Turtle()
            tim.color("white")
            tim.shape("square")
            tim.penup()
            tim.goto(self.coordinates[i])
            self.snake.append(tim)
        return self.snake
    def snake_movement(self):
        for i in range(len(self.snake)-1,0,-1):
            x=self.snake[i-1].xcor()
            y=self.snake[i-1].ycor()
            self.snake[i].goto(x,y)
        self.snake[0].forward(10)
    def segment_adder(self):
        tim=Turtle()
        tim.penup()
        tim.hideturtle()
        tim.goto(self.snake[-1].position())
        tim.color("white")
        tim.shape("square")
        tim.showturtle()
        self.snake.append(tim)
    def condition_check(self):
        body=self.snake[1:]
        for i in body:
            if self.snake[0].distance(i)<5:
                return False
        return True