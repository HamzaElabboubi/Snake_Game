from turtle import Turtle
import random

class Food(Turtle):

    def __init__(self, shape = "classic", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.shape ("circle")
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=0.5)
        self.color("blue")
        self.speed("fastest")
        self.Refrech()
       

    def Refrech(self):
        random_x  =random.randint(-280,280)
        random_y  =random.randint(-280,280)
        self.goto(x=random_x,y=random_y)