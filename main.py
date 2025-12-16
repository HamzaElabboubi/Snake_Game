from turtle import Turtle,Screen
import time
from Score import Score
from Food import Food   
from Snake_Classe import Snake
screen = Screen()
screen.setup(width=600,height=600)
screen.title("My snake game")
screen.bgcolor("#675B85")
screen.tracer(0)
screen.listen()

snake = Snake()
score = Score()
food = Food()

screen.onkey(snake.Right,"Right")
screen.onkey(snake.down,"Down")
screen.onkey(snake.Left,"Left")
screen.onkey(snake.up,"Up")



game_is_on =True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    
    snake.move()

    if snake.head.distance(food)<15:
        food.Refrech()
        score.increment_score()
        snake.add_segment()

    if snake.head.xcor()>280 or snake.head.ycor()>280 or snake.head.xcor()<-280 or snake.head.ycor()< - 280:
        score.reset()
        snake.reset()

    for segment in snake.segment[1:]:
        if snake.head.distance(segment)<10:
            score.reset()
            snake.reset()

screen.exitonclick()

