from turtle import Turtle,Screen
from snake_body import Snake
from apple import Apple
import time
from score_board import Score
def right_turn():
    segments[0].right(90)
def left_turn():
    segments[0].left(90)  
screen=Screen()
screen.listen()
screen.bgcolor("black")
screen.setup(600,600)
screen.title("My Snake Game")
screen.tracer()
obj_snake=Snake()
segments=obj_snake.snake_body()
screen.update()
apple=Apple()
j=0
score=Score()
score.score_board(j)
coord=apple.apple_maker()
screen.onkey(right_turn,"d")
screen.onkey(left_turn,"a")
while True:
    screen.update()
    time.sleep(0.1)
    obj_snake.snake_movement()
    if segments[0].xcor()>280 or segments[0].xcor()<-280 or segments[0].ycor()>280 or segments[0].ycor()<-280 or obj_snake.condition_check()==False :
        t=Turtle()
        t.penup()
        t.hideturtle()
        t.goto(-50,0)
        t.color("blue")
        t.write(f"Game Over",font=("Arial",24,"normal"))
        break
    if segments[0].distance(coord)<20:
        apple.hideturtle()
        coord=apple.apple_maker()
        apple.showturtle()
        j=j+1
        obj_snake.segment_adder()
        score.score_board(j)
    screen.update()     
screen.exitonclick()