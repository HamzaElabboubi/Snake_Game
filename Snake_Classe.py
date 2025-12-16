from turtle import Turtle,Screen


POSITION = [(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE= 20
UP=90
DOWN = 270
LEFT=180
RIGHT=0


class Snake:
    def __init__(self):
        self.segment=[]
        self.creatSnake()
        self.head = self.segment[0]

    def creatSnake(self):

        for _ in range(3):
            newSnake = Turtle(shape="square")
            newSnake.penup()
            newSnake.goto(POSITION[_])
            self.segment.append(newSnake)
            
    def add_segment(self):
        last_segment = self.segment[-1]              # la queue
        x = last_segment.xcor()
        y = last_segment.ycor()

        newsnake = Turtle(shape="square")
        newsnake.penup()
        newsnake.goto(x, y)                          # positionner correctement
        self.segment.append(newsnake)

    def move(self):
        for i in range(len(self.segment)-1,0,-1):
            newx=self.segment[i-1].xcor()
            newy = self.segment[i-1].ycor()
            self.segment[i].goto(newx,newy)
        self.segment[0].forward(MOVE_DISTANCE)

    def up(self):
        if self.segment[0].heading()!=DOWN:
             self.segment[0].setheading(UP)
    
    def down(self):
        if self.segment[0].heading()!=UP:
            self.segment[0].setheading(DOWN)


    def Right(self):
        if self.segment[0].heading()!=LEFT:
            self.segment[0].setheading(RIGHT)

    def Left(self):
        if self.segment[0].heading()!=RIGHT:
            self.segment[0].setheading(LEFT)

    def reset(self):
        for seg in self.segment:
            seg.goto(1000,1000)
        self.segment.clear()
        self.creatSnake()
        self.head = self.segment[0]